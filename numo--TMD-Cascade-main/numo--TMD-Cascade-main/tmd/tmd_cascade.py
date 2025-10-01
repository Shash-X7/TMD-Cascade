"""
TNMD (TMD‑Numocore Consciousness Recognition Cascade).

This module enhances swirl vectors produced by `swirl_vectors.py` using
temporal‑multi‑dimensional (TMD) kernels tailored to Numocore.  It is inspired
by the original TMD pattern enhancement but adds naming consistency for the
Numocore UPS project.
"""

from __future__ import annotations

from typing import Dict
import numpy as np
from scipy import signal


class TNMDCascade:
    def __init__(self) -> None:
        self.kernels = self._init_kernels()

    def _init_kernels(self) -> Dict[str, np.ndarray]:
        return {
            'nutrition': signal.windows.gaussian(21, std=3.0),
            'movement': signal.windows.gaussian(21, std=2.5),
            'connection': signal.windows.gaussian(21, std=4.0),
            'rest': signal.windows.gaussian(21, std=3.5),
        }

    def enhance(self, swirl: np.ndarray, weights: Dict[str, float] | None = None) -> Dict[str, Dict[str, float]]:
        if weights is None:
            weights = {k: 1.0 for k in self.kernels.keys()}
        results: Dict[str, Dict[str, float]] = {}
        domains = list(self.kernels.keys())
        for i, domain in enumerate(domains):
            base_signal = np.array([swirl[i]] * 21)
            enhanced_signal = np.convolve(base_signal, self.kernels[domain], mode='same')
            enhanced_signal *= weights.get(domain, 1.0)
            results[domain] = {
                'peak': float(np.max(enhanced_signal)),
                'mean': float(np.mean(enhanced_signal)),
                'std': float(np.std(enhanced_signal)),
            }
        return results


if __name__ == '__main__':
    # Example usage via CLI for testing
    import argparse
    parser = argparse.ArgumentParser(description="Enhance swirl vector using TNMD cascade")
    parser.add_argument('--swirl', nargs=4, type=float, required=True, help="Four‑dimensional swirl vector")
    args = parser.parse_args()
    cascade = TNMDCascade()
    result = cascade.enhance(np.array(args.swirl))
    print(result)