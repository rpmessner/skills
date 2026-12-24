# Review: sk-xr6.91

## Round 1 (at 11df5fc)
- **Important (Risk):** the republish drop wrote a factory `hold` row (`cause='owner'`) that nothing closed, so Foreman would read the build as held at every later stage move. Sent back in round 2.

## Round 2 (at 56d7408)
- The drop no longer writes a stage-log row. It writes one loop note, `Dropped finishing slot asks: <ticket job>…; superseded by <PR URL> at <head>`, under the loop record lock. The docket queue hold and its release on merge and on a later round are unchanged.
- Tests assert that no `hold` event follows a republish drop, that the note appears once, and that release happens on retire and on a later round. A same-head publish and another ticket's ask are left alone.
- Standards: follows the existing `note()` pattern. Spec: round-1 finding met, and the scope held.

Result: pass.
