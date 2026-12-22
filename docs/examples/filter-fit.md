# Worked author example · Choosing a predictor

This original problem uses the distinction between measured moments and individual observations. It tests a choice of method, a derivation and a practical interpretation. The names and worked steps below are author material. The first screen shows only the scenario and the first question.

## Proposed record

The JSON matches the [playable record](../../content/filter-fit/case.json). The documentation test compares both records with the [exercise format](../exercise-format.md).

```json
{
  "version": 1,
  "id": "filter-fit.case",
  "family": "filter-fit",
  "role": "case",
  "revision": 1,
  "area": "mlsp",
  "skills": ["probability", "linear-algebra", "optimisation"],
  "mode": "model",
  "minutes": 5,
  "scenario": "A greenhouse lost its raw calibration log. Two centred sensor readings $x=(x_1,x_2)^T$ must predict a centred reference reading $d$ using a fixed linear rule $w^T x$. Large errors are costly, with twice the error costing four times as much. Only these reliable averages remain. $E[x_1^2]=E[x_2^2]=2$, $E[x_1 x_2]=1$, $E[x_1 d]=1$, $E[x_2 d]=0$, $E[d^2]=1$. Assume these moments still apply.",
  "method_terms": ["Wiener", "normal equations", "LMS", "least mean squares", "MMSE"],
  "steps": [
    {
      "phase": "goal",
      "ask": "Which quantity would you minimise to decide whether the calibration is good?",
      "hints": [
        "Where does an error cost the greenhouse something?",
        "Which power of the residual gives the stated cost ratio, and how can you combine many such costs?"
      ],
      "reference": "Minimise $J(w)=E[(d-w^T x)^2]$. This measures average output cost over future readings under the stated assumptions.",
      "criteria": ["Compare the prediction with d.", "Square the residual before averaging. A positive constant factor is immaterial."],
      "pitfall": "A small average signed residual can hide large errors of opposite signs."
    },
    {
      "phase": "method",
      "ask": "Can the stored averages determine the best fixed weights? Explain your route and one alternative that would need more data.",
      "hints": [
        "Which inputs would an update on an individual observation require?",
        "What kinds of products occur when you expand the cost for fixed weights?"
      ],
      "reference": "Yes. The averages determine the entire quadratic cost. Minimise it directly, complete the square or impose residual orthogonality. These give the fixed Wiener solution. A sample-by-sample LMS update needs an input and a matching target that the log no longer supplies.",
      "criteria": ["Connect the surviving second moments to a solvable objective.", "Explain why the absence of paired samples matters. Naming a method alone is insufficient."],
      "pitfall": "Losing the sample log removes one route to the weights. It leaves the relevant population moments intact."
    },
    {
      "phase": "work",
      "ask": "Write the first line that uses the averages. Find the weights and the minimum average cost.",
      "hints": [
        "Separate the constant, linear and quadratic contributions.",
        "With $R=E[xx^T]$ and $p=E[xd]$, what condition makes the gradient zero?"
      ],
      "reference": "Expansion gives $J=1-2w_1+2w_1^2+2w_1w_2+2w_2^2$. The gradient vanishes when $2w_1+w_2=1$ and $w_1+2w_2=0$. Thus $w=(2/3,-1/3)^T$. The input matrix has eigenvalues 1 and 3, so this is the unique minimum. Substitution gives $J=1/3$.",
      "criteria": ["Keep both cross terms or use the equivalent orthogonality equations.", "Obtain the weights and justify that this stationary point is a minimum.", "Check the output cost."],
      "pitfall": "Dropping the mixed term silently assumes uncorrelated sensors.",
      "numeric": {"label": "Minimum average cost to three decimals", "expected": 0.3333333333333333, "atol": 0.0005}
    },
    {
      "phase": "meaning",
      "ask": "The second sensor has zero correlation with the reference. Would unplugging it leave the best cost unchanged? Predict and justify.",
      "hints": [
        "Which relationship between the sensors has gone unused in that argument?",
        "What is the best attainable cost when the second weight is fixed at zero?"
      ],
      "reference": "Removing it raises the cost. With $w_2=0$, the best first weight is $1/2$ and the cost is $1/2$. The second sensor helps subtract variation in the first sensor that is unrelated to the target.",
      "criteria": ["Distinguish marginal correlation from usefulness alongside another input.", "Justify the direction of the cost change."],
      "pitfall": "Zero marginal correlation does not imply a zero coefficient in a joint linear predictor."
    }
  ],
  "sources": [
    {"locator": "02471 E22 2.3", "skill": "Recognise what can be inferred from stored correlations."},
    {"locator": "02471 week 4, 4.1", "skill": "Relate a fixed linear estimate to expected squared error."}
  ],
  "verification": "Use independent unit-variance centred a, b and c. Set x1 = a+b, x2 = b+c and d = a. The proposed residual is (a-b+c)/3, has variance 1/3 and is orthogonal to both readings."
}
```

## Independent checks

The construction in `verification` makes the moments jointly realisable. Enumerate the eight equally likely sign triples $(a,b,c)\in\{-1,1\}^3$. Their empirical averages give the stipulated moments exactly. With the proposed weights, the residual has zero inner product with both columns. The input moment matrix is positive definite, so there is no better linear predictor.

A checker should accept `0.333`, `0,333` and an unrounded decimal. It should reject `0.334` at the declared tolerance. A person using a fractional answer on paper can compare it directly. The number says nothing about whether the learner independently selected the method.

## How to change the decision

- **Contrast** — Keep the calibration goal and supply a finite table of paired readings instead of population moments. Ask which quantities must be estimated and why the empirical optimum could change on a new recording.
- **Transfer** — Use a new application and ask whether a proposed performance budget is attainable. Supply consistent lag statistics. Have the learner decide which bound matters before solving for any coefficients.

Validate these variants separately. This page contains one completed example.
