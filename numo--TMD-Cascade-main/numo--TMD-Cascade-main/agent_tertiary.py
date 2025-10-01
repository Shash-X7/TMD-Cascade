"""
Tertiary agent for synthesising recognition points and producing final guidance.

The tertiary agent takes outputs from the primary and secondary agents and
determines whether sufficient coherence has been achieved.  It surfaces
recognition points—domains where meaningful patterns are strongest—and
provides a final recommendation for the user.
"""
from __future__ import annotations

from typing import Dict, Any, List


class TertiaryAgent:
    """Synthesise recognition information from primary and secondary agents."""

    def summarise(self, primary_output: Dict[str, Any], secondary_output: Dict[str, Any]) -> Dict[str, Any]:
        """
        Summarise the results and decide on a final recommendation.

        Args:
            primary_output: Dictionary from the primary agent containing vectors and enhanced patterns.
            secondary_output: Dictionary from the secondary agent containing refined patterns.

        Returns:
            Dictionary with recognition points and a recommended domain or action.
        """
        # Use refined patterns if available; otherwise, fall back to primary
        patterns = secondary_output['refined_enhanced'] if secondary_output else primary_output['enhanced']

        recognition_points: List[Dict[str, Any]] = []
        for domain, stats in patterns['enhanced_patterns'].items():
            recognition_points.append({
                'domain': domain,
                'peak_amplitude': round(float(stats['peak_amplitude']), 4),
                'coherence': round(float(stats['coherence']), 4),
                'recognition_strength': round(float(stats['recognition_strength']), 4),
            })

        # Determine final recommended domain (most improved recognition strength)
        recommended = patterns['recommended_focus']
        threshold_met = bool(patterns['recognition_threshold_met'])
        overall_coherence = round(float(patterns['system_coherence']), 4)

        return {
            'recognition_points': recognition_points,
            'recommended_domain': recommended,
            'recognition_threshold_met': threshold_met,
            'system_coherence': overall_coherence,
        }