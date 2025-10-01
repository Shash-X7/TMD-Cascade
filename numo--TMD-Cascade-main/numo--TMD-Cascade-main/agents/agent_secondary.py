"""
Secondary agent for refining consciousness recognition.

The secondary agent reviews the enhanced patterns from the primary agent and
adjusts domain weights to focus on areas where recognition strength is low or
coherence is poor.  It then re‑applies the TMD amplifier with these new
weights to generate a refined set of metrics.
"""
from __future__ import annotations

from typing import Dict, Any

from tmd.tmd_cascade import TMDPatternEnhancer


class SecondaryAgent:
    """Refine pattern recognition by reweighting domains."""

    def __init__(self) -> None:
        self.tmd = TMDPatternEnhancer()

    def refine(self, primary_output: Dict[str, Any]) -> Dict[str, Any]:
        """
        Refine the enhanced patterns by focusing on weaker domains.

        Args:
            primary_output: Output dictionary from the primary agent containing
                the 'curl' vector and 'enhanced' patterns.

        Returns:
            Dictionary containing the newly enhanced patterns and recommended focus.
        """
        curl_vector = primary_output['curl']
        enhanced = primary_output['enhanced']

        # Determine which domains have the lowest recognition strength and coherence
        recognition_strengths: Dict[str, float] = {}
        for domain, stats in enhanced['enhanced_patterns'].items():
            recognition_strengths[domain] = stats['recognition_strength']

        # Invert strengths to give more weight to weaker domains
        total_strength = sum(recognition_strengths.values()) + 1e-8
        domain_weights = {domain: (total_strength - strength) / total_strength
                          for domain, strength in recognition_strengths.items()}

        refined = self.tmd.enhance_pattern(curl_vector, domain_weights=domain_weights)
        return {
            'refined_enhanced': refined,
            'domain_weights': domain_weights,
        }