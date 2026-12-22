# Week 6 · Following a reference across questions

**Status of the individual brief.** The surviving [Week 5 questions](../week5/questions.md) flag a concrete follow-up about event 97 in §4 and ambiguous references in §8. The [app design](../week5/research/app-design.md) also identifies the single-turn limit. These are the basis for this reconstruction. They do not establish the precise task agreed with Bo. That conversation remains unverified.

## Demonstration

A reader asks what became of the light mentioned in event 97. Repeating the original search can silently switch sources. The prototype keeps the first reference and expands its context within that source. Run from the repository root with Python 3.

```sh
python week6/followup.py event:97 40
python week6/followup.py event:6 0
python week6/followup.py image:6
python week6/test_followup.py
```

The first result separates the cited lines L3348–3398 from 40 subsequent lines marked +. In L3430–3436 the reporter switches to Gibson, who considers a Morse signal and then checks the light with glasses. Appending that observation to Groves’s original account without a new attribution would change the witness. In the next pair of calls the same integer retrieves an event and a photograph. A bare 6 is rejected.

## Project plan

**Audience and material.** Students reading the British Titanic inquiry need to compare accounts even when their vocabulary differs. The archive contains the report, Beesley’s narrative and photographs. Reading it requires attention to ship time, witness roles, and whether an identification was made during the watch or in retrospect.

**Decision.** Keep the evidence handle visible, with a type and an ID. The user decides when to widen the passage. The code reuses the Week 5 read-only query layer. Its output is a live local lookup. It neither calls a model nor stores a chat transcript. The [Week 5 model-call log](../week5/research/verification.md) documents the separate earlier experiment.

**Next test.** Ask readers to attribute each light sighting to a witness before and after expanding the passage. The retrieval tests cover source boundaries and collisions. They cannot measure whether readers understand the change in speaker.

**Two methods.** Role play would let a player decide whether to call the captain with only the information available on watch. A relationship network could separate a direct sighting from one passed on through an officer. Both depend on keeping names and time attached to a claim.

[Open questions](questions.md)
