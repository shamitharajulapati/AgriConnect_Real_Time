import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from rewrite_common import apply_pairs

pairs = [
("Zhang et al. apply boosting ensembles to fresh-produce price prediction [6]. Ensembles can capture nonlinear interactions, but they need suitable training examples and a test strategy that respects time. We train and deploy no boosting model for the live estimate. The paper is a candidate baseline for later experiments once more predictors and a properly sampled market history exist. It does not show that boosting would beat our current baseline on our data.",
 "Zhang et al. apply boosting ensembles to fresh-produce price prediction [6]. Ensembles can capture nonlinear interactions, but they need suitable training examples and a test strategy that respects time. We train and deploy no boosting model for the live estimate. The paper is a candidate baseline for later experiments once more predictors and a properly sampled market history exist. It does not show that a boosting model would beat our current baseline on our data."),

("Li and Lian forecast wholesale agricultural prices by correcting the residuals left after a first estimate [7]. Residual correction targets systematic error that a base model misses.",
 "Li and Lian forecast wholesale agricultural prices using combined residual correction on top of a first estimate [7]. Residual correction targets systematic error that a base model misses."),

("IoT studies point to a possible future source of field-specific measurements; sensors are not part of the present prototype. Boosting, residual correction, decomposition, and deep learning are candidates for later experiments. We will not add them just because they are more complex.",
 "IoT studies point to a possible future source of field-specific measurements; sensors are not part of the present prototype. Candidates for later experiments include boosting, residual correction, decomposition, and deep learning. We will not add them just because they are more complex."),
]

apply_pairs(pairs, "ch02_fix")
