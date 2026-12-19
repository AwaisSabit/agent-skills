"""Isolation and entitlement tests for tenancy.py.

The tests that matter most in a multi-tenant system: one tenant
cannot read, list, or guess another tenant's records, and plan
limits hold even when the caller asks directly.

Run from this folder:

    python3 -m unittest test_tenancy -v
"""

import unittest

from tenancy import PLANS, NotFound, PlanLimitReached, Store, Tenant, TenantScope


class TenancyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.store = Store()
        self.store.add_tenant(Tenant("tenant-a", "City Bakery", PLANS["starter"]))
        self.store.add_tenant(Tenant("tenant-b", "Metro Cafe", PLANS["growth"]))
        self.bakery = TenantScope(self.store, "tenant-a", actor="owner-a")
        self.cafe = TenantScope(self.store, "tenant-b", actor="owner-b")

    def test_other_tenant_branch_is_not_found_by_id(self) -> None:
        branch = self.bakery.create_branch("Main")
        with self.assertRaises(NotFound):
            self.cafe.get_branch(branch.id)

    def test_listing_never_includes_other_tenants(self) -> None:
        self.bakery.create_branch("Main")
        self.cafe.create_branch("Main")
        self.cafe.create_branch("Riverside")
        self.assertEqual(len(self.bakery.list_branches()), 1)
        self.assertEqual(len(self.cafe.list_branches()), 2)
        self.assertTrue(
            all(b.tenant_id == "tenant-a" for b in self.bakery.list_branches())
        )

    def test_starter_plan_refuses_second_branch(self) -> None:
        self.bakery.create_branch("Main")
        with self.assertRaises(PlanLimitReached):
            self.bakery.create_branch("Second")

    def test_staff_limit_is_enforced(self) -> None:
        for _ in range(PLANS["starter"].max_staff):
            self.bakery.add_staff()
        with self.assertRaises(PlanLimitReached):
            self.bakery.add_staff()

    def test_refusals_are_audited(self) -> None:
        self.bakery.create_branch("Main")
        with self.assertRaises(PlanLimitReached):
            self.bakery.create_branch("Second")
        refused = [e for e in self.store.audit_log if not e.allowed]
        self.assertEqual(len(refused), 1)
        self.assertEqual(refused[0].action, "create_branch")
        self.assertEqual(refused[0].tenant_id, "tenant-a")

    def test_unknown_tenant_is_not_found(self) -> None:
        with self.assertRaises(NotFound):
            TenantScope(self.store, "tenant-zzz", actor="nobody")


if __name__ == "__main__":
    unittest.main()
