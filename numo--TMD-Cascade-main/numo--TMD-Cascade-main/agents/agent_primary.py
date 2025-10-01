"""
Primary agent for the Numocore Universal Pattern Space.

This agent performs the first pass of pattern recognition.  It extracts intention
and attention vectors, computes the swirl (curl) and applies a standard TMD
amplification to obtain basic recognition metrics.  The results can be passed
to secondary and tertiary agents for further refinement.
"""
from __future__ import annotations

from typing import Dict, Any

from pattern_recognition.swirl_vectors import process_input
from tmd.tmd_cascade import TMDPatternEnhancer


class PrimaryAgent:
    """Compute initial consciousness patterns and metrics."""

    def __init__(self) -> None:
        self.tmd = TMDPatternEnhancer()

    def analyse(self, user_input: str) -> Dict[str, Any]:
        """
        Analyse user input and return intention, attention, curl and enhanced signals.

        Args:
            user_input: Raw text from the user.

        Returns:
            Dictionary with the extracted vectors and TMD enhancement statistics.
        """
        swirl_results = process_input(user_input)
        curl_vector = swirl_results['swirl']
        enhanced = self.tmd.enhance_pattern(curl_vector)
        return {
            'intention': swirl_results['intention'],
            'attention': swirl_results['attention'],
            'curl': curl_vector,
            'enhanced': enhanced,
        }