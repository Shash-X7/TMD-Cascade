"""
Swirl vector extraction for the Universal Pattern Space.

This module takes natural language input or questionnaire responses and computes
two primary vectors representing **intention** and **attention** across the
Four Engines (Nutrition, Movement, Connection, Rest).  It then calculates a
swirl vector—the cross product of intention and attention—that encodes the
dynamic interaction between what a person *means* (intention) and what they
focus on (attention).  The swirl vector is the gateway into the Universal
Pattern Space and feeds downstream TMD and agentic systems.
"""

from __future__ import annotations

from typing import Dict, List, Tuple
import numpy as np
import argparse

# Domain keyword lists can be extended or loaded from config
DOMAIN_KEYWORDS: Dict[str, List[str]] = {
    'nutrition': ['eat', 'food', 'hunger', 'nourish', 'fuel', 'diet', 'meal', 'vegetable', 'fruit'],
    'movement': ['exercise', 'move', 'stretch', 'active', 'body', 'walk', 'run', 'yoga'],
    'connection': ['relate', 'connect', 'share', 'community', 'love', 'family', 'friend', 'talk', 'emotion'],
    'rest': ['sleep', 'relax', 'restore', 'peace', 'calm', 'rest', 'nap', 'breath', 'breathe'],
}


def extract_intention_attention(tokens: List[str]) -> Tuple[np.ndarray, np.ndarray]:
    """Compute normalised intention and attention vectors based on tokens.

    Args:
        tokens: Tokenised words from input text.

    Returns:
        A tuple (intention_vector, attention_vector).
    """
    intention = np.zeros(4)
    attention = np.zeros(4)
    domains = list(DOMAIN_KEYWORDS.keys())
    for idx, token in enumerate(tokens):
        weight = 1.0 + (idx / len(tokens))
        for i, domain in enumerate(domains):
            if any(keyword in token for keyword in DOMAIN_KEYWORDS[domain]):
                intention[i] += 1
                attention[i] += weight
    intention /= (np.linalg.norm(intention) + 1e-8)
    attention /= (np.linalg.norm(attention) + 1e-8)
    return intention, attention


def compute_swirl(intention: np.ndarray, attention: np.ndarray) -> np.ndarray:
    """Compute the swirl (curl) vector as a simplified 4D cross product."""
    swirl = np.array([
        intention[1] * attention[2] - intention[2] * attention[1],
        intention[2] * attention[0] - intention[0] * attention[2],
        intention[0] * attention[1] - intention[1] * attention[0],
        np.dot(intention, attention),
    ])
    return swirl


def process_input(text: str) -> Dict[str, np.ndarray]:
    """Process raw input text and return the intention, attention and swirl vectors."""
    tokens = text.lower().split()
    I, A = extract_intention_attention(tokens)
    swirl = compute_swirl(I, A)
    return {'intention': I, 'attention': A, 'swirl': swirl}


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute swirl vectors from input text")
    parser.add_argument('text', help="User input or questionnaire response")
    args = parser.parse_args()
    result = process_input(args.text)
    for key, vec in result.items():
        print(f"{key}: {vec}")


if __name__ == '__main__':
    main()