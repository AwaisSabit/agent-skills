"""Multi-tenancy in miniature: isolation, entitlements, audit.

A generic platform where many businesses (tenants) share one system.
Three rules this example demonstrates:

1. Every record carries its tenant id, and every read goes through
   a tenant scope. Asking for another tenant's record returns
   "not found", exactly as if it did not exist — the response must
   not confirm that the record is real.
2. Plan limits are enforced in the service layer, on the server,
   at the moment of the action. Hiding a button in the interface
   is not enforcement.
3. Sensitive actions write an audit entry: who, which tenant,
   what, and whether it was allowed.

This is an in-memory sketch of the shape, not a production system:
a real service enforces the same rules in its database queries and
request handlers. See the skill for how that maps to a framework.

Run it:

    python3 tenancy.py
"""

from dataclasses import dataclass, field


class NotFound(Exception):
    """The record does not exist — or is not yours. Same answer."""


class PlanLimitReached(Exception):
    """The tenant's plan does not allow this action."""


@dataclass(frozen=True)
class Plan:
    name: str
    max_branches: int
    max_staff: int


PLANS = {
    "starter": Plan("starter", max_branches=1, max_staff=3),
    "growth": Plan("growth", max_branches=5, max_staff=25),
}


@dataclass
class Tenant:
    id: str
    name: str
    plan: Plan


@dataclass
class Branch:
    id: str
    tenant_id: str
    name: str


@dataclass
class AuditEntry:
    tenant_id: str
    actor: str
    action: str
    allowed: bool


@dataclass
class Store:
    """All tenants' data in one place, as in a shared database."""

    tenants: dict[str, Tenant] = field(default_factory=dict)
    branches: dict[str, Branch] = field(default_factory=dict)
    staff_counts: dict[str, int] = field(default_factory=dict)
    audit_log: list[AuditEntry] = field(default_factory=list)
    _next_branch: int = 1

    def add_tenant(self, tenant: Tenant) -> None:
        self.tenants[tenant.id] = tenant
        self.staff_counts[tenant.id] = 0

    def audit(self, tenant_id: str, actor: str, action: str, allowed: bool) -> None:
        self.audit_log.append(AuditEntry(tenant_id, actor, action, allowed))


class TenantScope:
    """The only door to tenant data. Every query is pre-filtered."""

    def __init__(self, store: Store, tenant_id: str, actor: str) -> None:
        if tenant_id not in store.tenants:
            raise NotFound(f"tenant {tenant_id}")
        self.store = store
        self.tenant = store.tenants[tenant_id]
        self.actor = actor

    def list_branches(self) -> list[Branch]:
        return [
            branch
            for branch in self.store.branches.values()
            if branch.tenant_id == self.tenant.id
        ]

    def get_branch(self, branch_id: str) -> Branch:
        branch = self.store.branches.get(branch_id)
        if branch is None or branch.tenant_id != self.tenant.id:
            # Same error for "does not exist" and "belongs to another
            # tenant": never confirm another tenant's data exists.
            raise NotFound(f"branch {branch_id}")
        return branch

    def create_branch(self, name: str) -> Branch:
        if len(self.list_branches()) >= self.tenant.plan.max_branches:
            self.store.audit(self.tenant.id, self.actor, "create_branch", False)
            raise PlanLimitReached(
                f"{self.tenant.plan.name} plan allows "
                f"{self.tenant.plan.max_branches} branch(es)"
            )
        branch_id = f"branch-{self.store._next_branch}"
        self.store._next_branch += 1
        branch = Branch(branch_id, self.tenant.id, name)
        self.store.branches[branch_id] = branch
        self.store.audit(self.tenant.id, self.actor, "create_branch", True)
        return branch

    def add_staff(self) -> int:
        if self.store.staff_counts[self.tenant.id] >= self.tenant.plan.max_staff:
            self.store.audit(self.tenant.id, self.actor, "add_staff", False)
            raise PlanLimitReached(
                f"{self.tenant.plan.name} plan allows "
                f"{self.tenant.plan.max_staff} staff"
            )
        self.store.staff_counts[self.tenant.id] += 1
        self.store.audit(self.tenant.id, self.actor, "add_staff", True)
        return self.store.staff_counts[self.tenant.id]


def main() -> None:
    store = Store()
    store.add_tenant(Tenant("tenant-a", "City Bakery", PLANS["starter"]))
    store.add_tenant(Tenant("tenant-b", "Metro Cafe", PLANS["growth"]))

    bakery = TenantScope(store, "tenant-a", actor="owner@city-bakery")
    cafe = TenantScope(store, "tenant-b", actor="owner@metro-cafe")

    main_branch = bakery.create_branch("City Bakery — Main")
    print(f"created: {main_branch.id} for {bakery.tenant.name}")

    # Isolation: the cafe cannot see or fetch the bakery's branch,
    # even knowing its exact id.
    print(f"cafe sees {len(cafe.list_branches())} branches of its own")
    try:
        cafe.get_branch(main_branch.id)
    except NotFound:
        print("cafe fetching bakery branch by id: not found")

    # Entitlement: starter allows one branch. The second is refused
    # by the service, not by a hidden button.
    try:
        bakery.create_branch("City Bakery — Second")
    except PlanLimitReached as error:
        print(f"second branch refused: {error}")

    # Growth plan has room; the same action succeeds there.
    cafe.create_branch("Metro Cafe — Main")
    cafe.create_branch("Metro Cafe — Riverside")
    print(f"cafe branches now: {len(cafe.list_branches())}")

    print("audit log:")
    for entry in store.audit_log:
        verdict = "allowed" if entry.allowed else "refused"
        print(f"  {entry.tenant_id} {entry.actor} {entry.action}: {verdict}")


if __name__ == "__main__":
    main()
