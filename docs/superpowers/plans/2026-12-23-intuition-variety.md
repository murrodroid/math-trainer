# Intuition variety across 27 skills

Follow the [curriculum](../../curriculum.md#expanded-intuition-practice) and [authoring procedure](../../authoring.md). Keep the existing two verbal forms and separate [delayed checks](../../learning-design.md#skill-practice).

- [x] Reproduce early repeats after a skip and with a fixed random draw in the [rotation tests](../../../tests/test_intuition_variety.py).
- [x] Keep the four existing prompts per skill and add 16 new reasoning tasks per skill. Have a separate reviewer check each set for correctness, assumptions, distinct reasoning and short verbal answers.
- [x] Verify that each skill reaches 20 distinct prompts before a repeat. Check that skips survive restarts, preserve first-rating eligibility and add no attempts. Confirm that completed repeats add no evidence.
- [x] Reshuffle later rounds. Test three consecutive rounds with alternating demands and a gap of at least eight questions between appearances.
- [x] Check the browser route, prompt disclosure and independent ratings. Include the expanded sets in [release validation](../../../math_trainer/validate.py) and check documentation links.

Run the [integration checks](../../parallel-work.md) on the final commit before publishing.
