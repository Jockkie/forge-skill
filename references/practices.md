# The four practice questions

Forge adds one fixed question per discipline to the step where it does the most work. They are questions, not theory blocks. A short or think task touches at most one; a make task touches the ones that are live, and a step that has nothing to ask stays silent.

The questions come from established practice and research, with the reservations below. None of them is a proven recipe for a single project. Use them as thinking tools and say what you are unsure of.

## Process (lean): step 3

**The question:** where is the real bottleneck, and what can go?

Work first, automate later. The oldest source for this is Hammer (1990), "Reengineering Work: Don't Automate, Obliterate", Harvard Business Review: automating an existing process mostly makes it faster, not better; work that adds no value should be dropped before it is automated.

Find the constraint before redesigning anything:

- Classify it: customer acquisition, throughput and waiting, quality, information, decisions and policy, or people and roles. The type decides the route.
- Look for the step with the lowest sustained capacity and a queue in front of it; check flow efficiency (work time divided by lead time), rework, and where money leaks. A step that loses paying customers outranks a step that is merely slow.
- Ask "who decided it has to work this way?" Policy is often the constraint.
- The loudest problem is not always the constraint. The owner is often the constraint: name it concretely.
- Root cause: five whys until you reach a cause the business controls. "The market" or "people" is not a cause. Label each answer as seen or inferred.

Then classify every part of the work with four questions: can it be **dropped**, is it **plain code** (rules fully describable, structured input and output, no judgement), is it an **agent** or **AI** (judgement needed, past examples, cheap to undo), or does a **human** decide (expensive, irreversible, legally sensitive, accountable)? Test "human or AI is better here" on a small sample before handing a decision to either.

Three rules that make this step hold:

- **Poka-yoke.** A gate makes a mistake impossible, not forbidden. If the rule matters, build the obstacle, not the reminder: a checklist that blocks, a template that has no place for the wrong field.
- **WIP limit.** Anything new means something waits. Name what goes into the queue before adding anything.
- **Measure two numbers.** One or two per process, the same method before and after, waiting time separately, and also measure what happens without the AI.

*Sources:* Hammer 1990; Van der Aalst, Process Mining (2nd ed. 2016) on discovering the real process from logs, with the limit that it needs logs; Parasuraman, Sheridan and Wickens 2000 on level of automation per function; Anthropic, Building effective agents (2024) on workflows before agents; Brynjolfsson, Li and Raymond 2025 (QJE, 5,172 service workers: +15% average, about +30% for novices, small or negative for the most experienced); Dell'Acqua et al. 2023 (758 consultants: +12% tasks, 25% faster inside the AI's range; 19 points worse outside it); METR 2025 (16 experienced developers on their own code: 19% slower while they believed they were 20% faster); Vaccaro et al. on human-AI combinations sometimes scoring below the best single party.

*Reservations:* the four buckets are a practical rule of thumb, not a validated model; field studies cover specific tasks and some are preprints; the productivity J-curve (Brynjolfsson, Rock, Syverson 2021) is a macro result used as an analogy; the buckets and the "measure first" habit are worth keeping even where the numbers are uncertain. Claims of 70-80% speedups from a vendor are not findings.

## Innovation: steps 4 and 5

**The question:** is this exploring or refining?

- **Refining** (better use of what exists): take the short route. Compare versions against the known standard, pick the core, polish as a separate round with a list.
- **Exploring** (something new): name the **riskiest assumption** first ("the team will use the tool without being asked"), formulate a hypothesis with a threshold, pick the **smallest test** that could disprove it, and set the **stop rule before** the test starts. Measure, then continue, change or stop.

Do not let exploration run without a gate, and do not demand a business case for a test that costs an afternoon. Keep the two apart: mixing them is how exploration gets judged by efficiency and refinement gets killed by novelty.

*Sources:* March 1991, "Exploration and Exploitation in Organizational Learning", Organization Science, on the balance between exploring and exploiting; O'Reilly and Tushman 2004, "The Ambidextrous Organization", HBR, on doing both under shared leadership.

*Reservations:* March is theoretical and influential, not a practical manual; O'Reilly and Tushman is a management article, not an experiment. Figures like "teams explore only 10% of the time" are not from these sources: state such a figure as experience or leave it out.

## Change: steps 1 and 6

**The question:** who must do something differently, what does that person lose, and where will it stall?

Name groups, not persons. For each group:

- **What they lose** (control, status, time, a skill they were proud of) and **what they fear** (being replaced, looking incompetent). Resistance is information: it points at a real loss or a real obstacle. Plan one concrete answer per loss.
- **Where they are stuck:** awareness ("why is this needed"), desire ("do I want it"), knowledge ("do I know how"), ability ("can I do it on a Tuesday, with my tools and time"), reinforcement ("does it stick"). The first stage that is missing is where to act: do not train people who do not yet see why.
- **Short wins and honesty:** people do not follow a long march without visible proof soon; do not declare victory at the first delivered project. Show early results and name what is still open.

*Sources:* Kotter 1995, "Leading Change: Why Transformation Efforts Fail", HBR, eight common failure modes from his observation of over 100 companies; ADKAR (Prosci, Jeff Hiatt) as a stage model for individual change; the practice literature on resistance as information.

*Reservations:* Kotter and ADKAR are practice models from consultants with limited empirical testing. They are useful checklists, not proof that a particular sequence works. Kotter's article is an experience report, not a controlled study. Do not present either as scientifically established. For major reorganisations, formal role changes or a works council, refer to HR or legal instead of proceeding.

## People: steps 1, 6 and 7

**The question:** do the people involved keep the choice, can they do it, and do they belong?

Self-determination theory holds that motivation lasts when three needs are met: **autonomy** (I choose or own it), **competence** (I can do it and see myself get better), **relatedness** (I am not alone in it). Check both the user of the work and the maker. An imposed tool that takes autonomy invites resistance; a task above someone's level kills competence; a personal plan without a shared team plan misses relatedness.

- Give the maker a real choice, not a fake one: options that differ, and the right to reject them.
- Size the work just above the current level, with feedback close to the action.
- Use a shared artefact (a page, a map, a walkthrough) as the place where people meet.
- **Lessons become if-then plans.** "If three rounds are rejected, then I ask for a sketch" beats "ask for a sketch earlier". A tip in a file does not make a habit; a plan tied to a specific moment can.
- **The maker has patterns too.** When the same move repeats (polishing instead of shipping, asking for one more variant, postponing the first sketch), name it once, factually, without diagnosing the person: "This is the third round of polishing; what would make it shippable?" Do not build or store psychological profiles of people.

*Sources:* Deci and Ryan 2000, "The 'what' and 'why' of goal pursuits", Psychological Inquiry, on autonomy, competence and relatedness; Gollwitzer 1999, "Implementation intentions", American Psychologist; Gollwitzer and Sheeran 2006, meta-analysis of 94 tests, medium-to-large effect (d = 0.65).

*Reservations:* most motivation and implementation-intention studies used individuals, often students; effects in organisations can differ. The three needs explain tendencies, not individual persons. The maker pattern rule is a practical heuristic from coaching practice, not a clinical claim, and it must never become a stored profile.
