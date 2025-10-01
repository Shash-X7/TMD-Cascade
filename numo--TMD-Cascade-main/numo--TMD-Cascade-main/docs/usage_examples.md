# Usage Examples

This document provides simple examples of how to use the modules in the Numocore Universal Pattern Space to process user input and obtain consciousness recognition metrics.  These examples assume that you have installed the dependencies in a Python environment (see `requirements.txt`).

## 1. Computing Intention, Attention and Curl

The `pattern_recognition/swirl_vectors.py` module extracts intention and attention vectors from a user’s input and computes the consciousness curl.

```python
from pattern_recognition.swirl_vectors import SwirlVectorExtractor

# Create an instance of the extractor
extractor = SwirlVectorExtractor()

# Example user input
user_input = "I feel tired and disconnected, maybe I should go for a walk and eat better."

# Compute vectors
results = extractor.extract_vectors(user_input)

print("Intention vector:", results['intention'])
print("Attention vector:", results['attention'])
print("Curl vector:", results['curl'])
print("Numocore alignment score:", results['numocore_alignment'])
```

The output will show four‑element vectors corresponding to the Nutrition, Movement, Connection and Rest domains, along with a curl vector and an alignment score.

## 2. Amplifying with TMD

To amplify the curl and assess recognition readiness, use the `tmd/tmd_cascade.py` module.

```python
from tmd.tmd_cascade import TMDPatternEnhancer

# Suppose you obtained a curl vector from the previous example
curl = results['curl']

# Initialise the enhancer
enhancer = TMDPatternEnhancer()

# Enhance the pattern
enhanced = enhancer.enhance_pattern(curl)

print("System coherence:", enhanced['system_coherence'])
print("Recognition threshold met:", enhanced['recognition_threshold_met'])
print("Recommended focus domain:", enhanced['recommended_focus'])
```

The `enhance_pattern` function returns detailed statistics for each domain, the overall system coherence and a recommended domain to focus on.

## 3. Using Multi‑Agent Recognition

The `pattern_recognition/multi_agent_recognition.py` module coordinates multiple agents to iteratively refine recognition.  A simplified example:

```python
from pattern_recognition.multi_agent_recognition import MultiAgentRecognizer

recognizer = MultiAgentRecognizer()

# Pass the same user input as before
recommendation = recognizer.recognize(user_input)

print("Recommended domain:", recommendation['recommended_domain'])
print("Recognition points:", recommendation['recognition_points'])
```

This high‑level interface hides the details of the swirl and TMD agents and returns a concise summary.  For deeper control, you can call the individual agents directly.

## 4. Integrating Questionnaire Responses

If you want to incorporate answers from the NumoScore questionnaire, map each qualitative response to a numerical score (e.g., 0 for the lowest option up to 3 for the highest) and build a four‑element vector reflecting the user’s current state in the Nutrition, Movement, Connection and Rest domains.  This vector can then be fed into the Swirl extractor as part of the attention vector to provide richer context.

These examples demonstrate only the core capabilities; feel free to extend them to build chatbots, wellness applications or research tools.