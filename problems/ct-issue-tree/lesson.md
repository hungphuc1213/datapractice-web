# Issue Trees

An issue tree breaks a complex problem into smaller problems, level by level, until each leaf is something you can answer with data or act on.

## 1. Structure

```
Main issue
├── Sub-issue 1
│   ├── Sub-component 1.1
│   └── Sub-component 1.2
└── Sub-issue 2
    ├── Sub-component 2.1
    └── Sub-component 2.2
```

## 2. Two kinds of logic

**Vertical relationships**: each lower level must logically answer the question raised by the level above. If a parent asks "why did cost rise?", its children must be reasons for cost rising — nothing else.

**Horizontal relationships**: items on the same level must be:

- **Parallel**: same level of detail and same type (all causes, or all actions — not a mix).
- **ME**: no overlap between sub-issues.
- **CE**: together they cover all possible causes.

## 3. Example: why did recruitment cost rise?

- Recruitment cost = **# new employees** × **cost per hire**
  - # new employees
    - To replace leavers → job satisfaction fell; rehiring after layoffs
    - To grow the company → recent revenue growth; hiring ahead of growth
  - Cost per hire
    - To attract candidates → more competitive job market; roles needing rarer skills
    - To select candidates → policy change (more interview rounds); moved from in-house to outsourced recruiting

![An issue tree](/lessons/ct-issue-tree/issue-tree.svg)

Each leaf is a hypothesis with a data check (attrition rate, headcount plan, cost per channel, interview rounds per hire).

## 4. Make the branching meaningful

MECE is necessary but not sufficient.

- **2–5 branches per level, ideally 3.** Splitting customers into seven 10-year age bands is MECE but not insightful; online / takeaway / dine-in is.
- **Limit "Other".** "Other" always makes a split CE, but it explains nothing. If "Other" is large, split it.
- Choose splits that separate **different causes or different actions**.

## 5. Diagnostic vs solution trees

| Diagnostic tree (why?) | Solution tree (how?) |
|---|---|
| Root: "Why did profit fall?" | Root: "How can we increase TikTok Shop revenue?" |
| Branches are causes | Branches are options / levers |
| Leaves are hypotheses tested with data | Leaves are actions evaluated by impact and effort |

A common flow: diagnostic tree to find the cause, then solution tree for the cause you confirmed.

## 6. Practice

Build a 3-level solution tree for "How can we increase TikTok Shop's revenue?": start with Revenue = Buyers × Orders per buyer × AOV, or split by who pays (users / merchants), region or category. Then pick 1–2 leaves and find data showing they are feasible.

## Key takeaways

- Vertical logic: children answer the parent's question. Horizontal logic: parallel, ME, CE.
- 2–5 branches per level; avoid a big "Other".
- Diagnostic trees ask why; solution trees ask how.
