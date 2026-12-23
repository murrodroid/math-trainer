"""One location per skill. Lessons and quiz routes are alternate entry points."""

from .signal_book import BOOK as SIGNAL_BOOK, GROUPS as SIGNAL_GROUPS

FIELDS = {
    "algebra": ("Linear algebra", {
        "spaces": ("Vectors and spaces", ("vectors", "span", "basis-change", "polynomial-bases")),
        "systems": ("Maps and systems", ("linear-maps", "elimination", "rank-nullity", "determinants", "block-products")),
        "geometry": ("Geometry and approximation", ("orthogonality", "orthogonal-fit", "qr", "metric-fit", "minimum-norm")),
        "spectral": ("Eigenvalues and eigenvectors", ("eigenvectors", "spectrum", "diagonalisation", "spectral-bounds")),
        "structure": ("Matrix structure", ("adjoints", "matrix-structure", "normal-matrices", "positive-definite", "matrix-norms")),
        "factors": ("Matrix decompositions", ("cholesky", "svd", "polar-factors")),
        "derivatives": ("Matrix calculus", ("matrix-calculus",)),
    }),
    "foundations": ("Mathematical foundations", {
        "proof": ("Logic and proof", ("logic-tables", "quantifiers", "counterexamples", "induction", "recursive-trees")),
        "sets": ("Sets and functions", ("functions-and-sets", "relations", "infinite-lists")),
        "combinatorics": ("Counting and graphs", ("pigeonhole", "counting-identities", "overlap", "adjacency", "graph-walks")),
        "numbers": ("Numbers and polynomials", ("euclid", "congruences", "complex-roots", "polynomial-division", "polynomial-gcd")),
    }),
    "calculus": ("Calculus and analysis", {
        "differentiation": ("Limits and differentiation", ("limits", "derivative", "chain-rule", "taylor-error")),
        "several": ("Several variables", ("level-sets", "curvature", "shared-gradients")),
        "integrals": ("Integration and vector fields", ("integral", "change-of-variables", "fields", "potential-work")),
    }),
    "probability": ("Probability and statistics", {
        "events": ("Events and conditioning", ("outcome-mass", "event-dependence", "finite-sampling", "bayes", "conditional-means")),
        "distributions": ("Distributions", ("count-models", "success-counts", "rare-counts", "waiting-times", "hazard", "normal-scores")),
        "transforms": ("Functions of random variables", ("order-statistics", "transformed-variables", "sums-of-variables", "ratios", "gaussian-radius")),
        "estimation": ("Variation and estimation", ("sums-and-variation", "averages-and-approximation", "shared-noise", "tail-bounds", "intervals")),
        "prediction": ("Conditional prediction", ("covariance-and-prediction", "gaussian-conditioning")),
    }),
    "optimisation": ("Optimisation", {
        "minima": ("Optimality conditions", ("flat-extrema", "convexity", "constraints")),
        "updates": ("Numerical methods", ("gradient-step", "penalty-step")),
    }),
    "dynamics": ("Dynamics and control", {
        "differential": ("Differential equations", ("ode-modes", "oscillators", "jordan-chains")),
        "feedback": ("Feedback and control", ("sampled-feedback", "pid-control", "control-effort", "local-linearisation")),
    }),
    "ml": ("Machine learning", {
        "preparation": ("Data preparation", ("prediction-time", "data-audit", "array-axes", "distance-and-features")),
        "supervised": ("Regression and classification", ("line-fit", "likelihood-and-loss", "naive-bayes", "softmax", "tree-splits", "decision-costs")),
        "evaluation": ("Model selection and validation", ("validation-design", "learning-curves", "paired-errors", "ranking-and-calibration", "regularisation", "ensembles-and-variance")),
        "unsupervised": ("Unsupervised learning", ("pca", "cluster-starts", "clusters-and-mixtures", "mixture-update", "density-and-alerts")),
        "networks": ("Neural networks", ("network-output", "shared-kernels", "stride-and-pooling")),
        "text": ("Representations and attention", ("sequence-counts", "word-representations", "latent-semantics", "relative-embeddings", "embedding-transfer", "attention-mask", "attention-heads", "transformer-context")),
    }),
    "signals": ("Signal processing", {
        "frequency": ("Sampling and transforms", ("fourier-modes", "fourier-bins", "fft-scaling", "spectrograms")),
        "filtering": ("Filtering", ("frequency-filtering", "filter-before-decimating")),
        "images": ("Image processing", ("image-histograms", "image-distance", "convolution-or-correlation")),
    }),
    "decisions": ("Sequential decisions", {
        "planning": ("Dynamic programming", ("state-and-horizon", "policy-returns", "bellman-step", "value-and-policy-iteration")),
        "reinforcement": ("Reinforcement learning", ("exploring-actions", "returns-and-bootstraps", "on-and-off-policy", "multistep-returns", "shared-features", "eligibility-traces", "model-replay", "replay-targets")),
    }),
}

SIGNALS = {"signal-" + slug: slug for slug in SIGNAL_BOOK}
SIGNAL_SUBJECTS = {
    "sp-" + slugs[0]: (title, tuple("signal-" + slug for slug in slugs))
    for title, slugs in SIGNAL_GROUPS.items()
}
FIELDS["signals"][1].update(SIGNAL_SUBJECTS)
INDEX = {key: (field, subject) for field, (_, rows) in FIELDS.items()
         for subject, (_, keys) in rows.items() for key in keys}
MEMBERS = {key: (key,) for key in INDEX}
for field, (_, rows) in FIELDS.items():
    MEMBERS[field] = tuple(k for _, keys in rows.values() for k in keys)
    for subject, (_, skills) in rows.items():
        MEMBERS[subject] = skills
MEMBERS["all"] = tuple(INDEX)
ALGEBRA = MEMBERS["algebra"]

# Application exercises stay individually addressable. This links each to its closest reference.
APPLICATIONS = {
    "backpropagation": "shared-gradients", "gradient-descent": "gradient-step",
    "linear-maps": "linear-maps", "projection": "pca", "regression": "metric-fit",
    "logistic-regression": "likelihood-and-loss", "risk-decision": "decision-costs",
    "filter-fit": "covariance-and-prediction", "online-update": "gradient-step",
    "linear-flow": "ode-modes", "invariance": "level-sets", "rank": "rank-nullity",
    "counting": "graph-walks", "conditioning": "bayes", "sampling": "fourier-bins",
    "bellman": "bellman-step",
}

def lesson_reference(family, role=None):
    """A particular question can use a narrower technique than its catalogue entry."""
    if family == "conditioning" and role == "drill":
        return "conditional-means"
    if family == "counting" and role == "bridge":
        return "state-and-horizon"
    if family == "linear-flow":
        if role is None:
            return "chain-rule"
        return "eigenvectors" if role == "drill" else "ode-modes"
    return {
        "linear-maps": "matrix-calculus",
        "sampling": "filter-before-decimating",
        "online-update": "shared-features",
        "invariance": "chain-rule",
    }.get(family, APPLICATIONS[family])


# Prerequisites are optional, not locks. A previous sibling is a reading suggestion only.
PREPARE = {
    "span": ("vectors",), "basis-change": ("span",), "polynomial-bases": ("basis-change",),
    "linear-maps": ("vectors",), "elimination": ("linear-maps",),
    "rank-nullity": ("span", "elimination"), "determinants": ("elimination",),
    "block-products": ("linear-maps",), "orthogonality": ("vectors",),
    "orthogonal-fit": ("orthogonality", "span"), "qr": ("orthogonal-fit",),
    "metric-fit": ("orthogonal-fit", "positive-definite"), "minimum-norm": ("rank-nullity", "orthogonality"),
    "eigenvectors": ("linear-maps", "determinants"), "spectrum": ("eigenvectors",),
    "diagonalisation": ("eigenvectors", "basis-change"), "spectral-bounds": ("spectrum",),
    "adjoints": ("orthogonality", "complex-roots"), "matrix-structure": ("orthogonality", "qr"),
    "normal-matrices": ("adjoints", "diagonalisation"), "positive-definite": ("spectrum",),
    "matrix-norms": ("vectors", "linear-maps"), "cholesky": ("positive-definite",),
    "svd": ("normal-matrices", "matrix-norms"), "polar-factors": ("svd",),
    "matrix-calculus": ("chain-rule", "linear-maps"), "chain-rule": ("derivative",),
    "shared-gradients": ("chain-rule", "linear-maps"), "gradient-step": ("derivative",),
    "pca": ("svd", "sums-and-variation"), "bayes": ("event-dependence",),
    "decision-costs": ("conditional-means",), "bellman-step": ("conditional-means", "state-and-horizon"),
    "value-and-policy-iteration": ("bellman-step",), "jordan-chains": ("diagonalisation",),
    "covariance-and-prediction": ("orthogonal-fit", "sums-and-variation"),
    "fourier-modes": ("complex-roots",), "attention-heads": ("block-products", "softmax"),
    "line-fit": ("orthogonal-fit",), "constraints": ("level-sets",),
    "intervals": ("normal-scores", "averages-and-approximation"),
    "quantifiers": ("logic-tables",), "counterexamples": ("quantifiers",),
    "induction": ("quantifiers",), "recursive-trees": ("induction",),
    "relations": ("functions-and-sets",), "infinite-lists": ("functions-and-sets",),
    "pigeonhole": ("functions-and-sets",), "counting-identities": ("functions-and-sets",),
    "overlap": ("functions-and-sets",), "adjacency": ("relations", "linear-maps"),
    "graph-walks": ("adjacency",), "congruences": ("euclid",),
    "polynomial-gcd": ("polynomial-division", "euclid"),
    "derivative": ("limits",), "taylor-error": ("derivative",), "curvature": ("chain-rule",),
    "integral": ("derivative",), "change-of-variables": ("integral", "determinants"),
    "fields": ("vectors", "integral"), "potential-work": ("fields", "chain-rule"),
    "event-dependence": ("outcome-mass",), "finite-sampling": ("counting-identities", "outcome-mass"),
    "conditional-means": ("event-dependence",), "count-models": ("outcome-mass",),
    "success-counts": ("count-models", "counting-identities"), "rare-counts": ("success-counts",),
    "waiting-times": ("rare-counts",), "hazard": ("waiting-times", "derivative"),
    "normal-scores": ("sums-and-variation",), "order-statistics": ("event-dependence",),
    "transformed-variables": ("derivative", "outcome-mass"),
    "sums-of-variables": ("integral", "event-dependence"), "ratios": ("change-of-variables",),
    "gaussian-radius": ("change-of-variables", "normal-scores"),
    "sums-and-variation": ("outcome-mass",), "averages-and-approximation": ("sums-and-variation",),
    "shared-noise": ("sums-and-variation",), "tail-bounds": ("sums-and-variation",),
    "gaussian-conditioning": ("conditional-means", "covariance-and-prediction"),
    "flat-extrema": ("curvature",), "convexity": ("derivative",),
    "penalty-step": ("gradient-step",), "ode-modes": ("derivative",),
    "oscillators": ("ode-modes", "complex-roots"), "sampled-feedback": ("ode-modes",),
    "pid-control": ("sampled-feedback", "integral"), "control-effort": ("convexity",),
    "local-linearisation": ("taylor-error", "sampled-feedback"),
    "distance-and-features": ("vectors", "data-audit"), "likelihood-and-loss": ("event-dependence",),
    "naive-bayes": ("bayes",), "softmax": ("likelihood-and-loss",),
    "tree-splits": ("outcome-mass",), "validation-design": ("prediction-time",),
    "learning-curves": ("validation-design",), "paired-errors": ("validation-design",),
    "ranking-and-calibration": ("decision-costs",), "regularisation": ("penalty-step",),
    "ensembles-and-variance": ("shared-noise",), "cluster-starts": ("distance-and-features",),
    "clusters-and-mixtures": ("cluster-starts", "bayes"), "mixture-update": ("clusters-and-mixtures",),
    "density-and-alerts": ("integral",), "network-output": ("linear-maps", "shared-gradients"),
    "shared-kernels": ("convolution-or-correlation", "shared-gradients"),
    "stride-and-pooling": ("convolution-or-correlation",), "sequence-counts": ("event-dependence",),
    "word-representations": ("vectors",), "latent-semantics": ("svd", "word-representations"),
    "relative-embeddings": ("word-representations",), "embedding-transfer": ("word-representations", "validation-design"),
    "attention-mask": ("softmax",), "transformer-context": ("attention-heads", "attention-mask"),
    "fourier-bins": ("fourier-modes",), "fft-scaling": ("fourier-bins",),
    "spectrograms": ("fourier-bins",), "frequency-filtering": ("fourier-modes",),
    "filter-before-decimating": ("frequency-filtering", "fourier-bins"),
    "image-histograms": ("array-axes", "outcome-mass"), "image-distance": ("vectors",), "convolution-or-correlation": ("array-axes",),
    "state-and-horizon": ("conditional-means",), "policy-returns": ("state-and-horizon",),
    "exploring-actions": ("conditional-means",), "returns-and-bootstraps": ("policy-returns", "bellman-step"),
    "on-and-off-policy": ("returns-and-bootstraps",), "multistep-returns": ("returns-and-bootstraps",),
    "shared-features": ("gradient-step", "returns-and-bootstraps"),
    "eligibility-traces": ("multistep-returns",), "model-replay": ("bellman-step",),
    "replay-targets": ("model-replay", "on-and-off-policy"),
}


PREPARE.update({key: SIGNAL_BOOK[slug].related for key, slug in SIGNALS.items()})


def reference_url(key):
    return "/learn/signals/" + SIGNALS[key] if key in SIGNALS else "/reference/" + key


def references(units):
    from .algebra_book import BOOK
    from .core_skills import CORE
    from .foundation_notes import NOTES as foundations
    from .statistics_notes import NOTES as statistics
    from .application_notes import NOTES as applications

    chapters = BOOK | CORE
    for key, (title, purpose, derivation, pitfall, *_) in (foundations | statistics | applications).items():
        unit = units[key]
        chapters[key] = title, purpose, unit.idea, derivation, unit.example, pitfall, unit.source
    for key, slug in SIGNALS.items():
        c = SIGNAL_BOOK[slug]
        chapters[key] = (c.title, c.intro, c.sections[0][1], " ".join(t for _, t in c.sections[1:]),
                         " ".join(c.example), c.pitfall, "Signal processing")
    return chapters
