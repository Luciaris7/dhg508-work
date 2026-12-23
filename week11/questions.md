# Week 11 · Limits of the final run

- Could a new player leave the ridge without coaching? The [test](code/tests/playthrough.gd#L341-L356) checks exit and return. It does not measure how long the player spends looking for the prompt.
- Does the 390 × 844 layout work with a real phone and keyboard? [The browser run](code/CHANGELOG-1.8.md) emulates the viewport. Its input test uses a keyboard.
- Which scene retains resources after the headless runner finishes? The [test record](code/CHANGELOG-1.8.md) separates shutdown warnings from failed assertions. Isolating scenes would help identify the owner.
