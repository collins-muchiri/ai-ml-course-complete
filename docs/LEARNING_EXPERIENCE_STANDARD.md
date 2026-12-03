# Learning Experience Standard

**Applies to:** AI & ML Course Complete  
**Purpose:** Make each unit a complete, teachable and verifiable learning experience.

## Required learner sequence

1. **Orient:** identify the learner level, estimated effort, prerequisites, hardware and internet requirements.
2. **Understand:** explain the problem, key concepts, assumptions and at least one common failure mode.
3. **Observe:** follow a worked example with expected output and a short explanation of each major decision.
4. **Practice:** complete a guided task, then an independent task without copying the solution.
5. **Verify:** run the knowledge check, practical tests and a clean-kernel notebook execution.
6. **Apply:** complete the mini-project and document trade-offs, limitations and responsible-use considerations.
7. **Reflect and publish:** record progress, explain what was learned and link a reproducible portfolio artifact.

## Unit acceptance checklist

A unit is ready for learners when its README states:
- Target level, estimated hours, prerequisites and learning objectives.
- Required software, dependency versions, compute and network needs.
- Concepts, assumptions, worked examples and likely misconceptions.
- A guided lab and an independent exercise with expected results.
- A practical assessment with a marking rubric and an answer/feedback path.
- A project with inputs, deliverables, acceptance criteria and reproducibility instructions.
- Data, model and software provenance, licensing and privacy considerations.
- Further reading from primary documentation and optional video material.

## Assessment standard

Assess both knowledge and performance. Every unit should include:
- At least five knowledge questions covering its stated objectives.
- At least one executable practical task.
- Explicit expected outputs or testable acceptance criteria.
- Feedback that explains common wrong answers, not only the correct answer.
- A rubric covering correctness, reasoning, reproducibility and communication.

A notebook running successfully is necessary but does not alone prove conceptual mastery.

## Technical validation levels

- **Static:** required files, Markdown links, notebook JSON/nbformat structure and Python syntax.
- **Execution:** clean-kernel execution for fast, self-contained notebooks; unit tests for reusable code.
- **Integration:** capstone pipeline, API/application and model artefacts validated separately.
- **Manual review:** statistical validity, fairness, safety, accessibility and clarity of interpretation.

CI must state which level it checks. Heavy training and network downloads must be marked as scheduled/manual validation, not silently treated as passed.

## Accessibility and low-resource design

- Use semantic Markdown headings and descriptive link text.
- Provide text descriptions for diagrams and meaningful alt text for images.
- Never encode information by colour alone.
- Include keyboard-operable alternatives to interactive tasks.
- Give an offline or CPU-friendly route where feasible.
- State GPU, RAM, storage, time and network requirements before a learner starts.
- Do not make video viewing or paid services a prerequisite for assessed outcomes.

## Release gate

A curriculum release requires a passing required CI suite, reviewed learner-facing changes, updated progress/resource links, documented known limitations and a clean reproduction path for each capstone.
