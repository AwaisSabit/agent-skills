# Trade-off analysis

The full trade-off dimensions behind Step 4 of the architecture-design skill.

For each option, judge the same dimensions, and write the numbers
down:

- **Cost**: hosting, tooling, and the engineering hours to run it.
  A design that costs four times as much to run must justify the
  extra cost with a real need.
- **Complexity**: how many moving parts, how many things can fail,
  and how hard it is for a new person to understand.
- **Scalability**: what happens when the load grows ten times. Which
  part breaks first, and how is it fixed?
- **Reliability**: what happens when one part fails. How much of the
  system stops, and how does it recover?
- **Data consistency**: what must be true at the same time, and what
  may be briefly out of date. A payment and its record must agree;
  a cached menu may lag by a minute.
- **Team fit**: can the current team build and run it, or does it
  need skills the team does not have?
- **Change speed**: how fast can a small change go from code to
  production?

Use the project's real numbers where you have them. Where you do not,
state the assumption and model it — see the worked example, which
models cost and ops time from stated assumptions.
