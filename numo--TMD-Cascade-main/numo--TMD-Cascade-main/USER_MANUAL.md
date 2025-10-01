# User Manual

This manual guides you through setting up, running and extending the **The Massive Dynamics enhanced Numocore -OS**.  It assumes a basic familiarity with Python and terminal operations.

## 1. Prerequisites

* Python 3.8 or higher
* `pip` for installing packages
* A terminal (command line) environment
* (Optional) A virtual environment tool such as `venv` or `conda`

## 2. Installation

1. **Clone or download the repository.**  Unzip if necessary.
2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies** using the provided requirements file:
   ```bash
   pip install -r requirements.txt
   ```

## 3. Running the Core Functions

### 3.1 Intention–Attention and Swirl Extraction

Use the `SwirlVectorExtractor` class in `pattern_recognition/swirl_vectors.py` to process raw text:

```python
from pattern_recognition.swirl_vectors import process_input

text = "I feel anxious and sleepless. I want to eat healthier and exercise more."
vectors = process_input(text)
print(vectors)
```

This returns a dictionary with `intention`, `attention` and `swirl` vectors.  The vectors correspond to the four Numocore domains: Nutrition, Movement, Connection and Rest.

### 3.2 Temporal‑Multi‑Dimensional (TMD) Amplification

To enhance the curl and obtain coherence statistics, use the `TMDPatternEnhancer`:

```python
from tmd.tmd_cascade import TMDPatternEnhancer

enhancer = TMDPatternEnhancer()
curl_vector = vectors['swirl']
results = enhancer.enhance_pattern(curl_vector)

print(results['enhanced_patterns']['nutrition'])
print("System coherence:", results['system_coherence'])
print("Recommended focus:", results['recommended_focus'])
```

### 3.3 Multi‑Agent Recognition

For a high‑level interface that combines swirl extraction, TMD amplification and integration, use the `MultiAgentRecognizer`:

```python
from pattern_recognition.multi_agent_recognition import MultiAgentRecognizer

recognizer = MultiAgentRecognizer()
recommendation = recognizer.recognize(text)
print(recommendation)
```

This returns the recommended domain requiring attention, the system coherence and recognition points for each domain.

## 4. Working with the Agents

The `agents` package defines three classes—`PrimaryAgent`, `SecondaryAgent` and `TertiaryAgent`—to emulate multi‑perspective thinking:

1. **PrimaryAgent** extracts vectors and performs initial TMD amplification.
2. **SecondaryAgent** analyses the primary output, identifies weak domains and re‑weights them for another amplification pass.
3. **TertiaryAgent** synthesises results from the two passes and provides a final recommendation.

Example usage:

```python
from agents.agent_primary import PrimaryAgent
from agents.agent_secondary import SecondaryAgent
from agents.agent_tertiary import TertiaryAgent

primary = PrimaryAgent()
secondary = SecondaryAgent()
tertiary = TertiaryAgent()

primary_output = primary.analyse(text)
secondary_output = secondary.refine(primary_output)
final_recommendation = tertiary.summarise(primary_output, secondary_output)

print(final_recommendation)
```

## 5. Integrating Questionnaire Data

If you wish to incorporate responses from the NumoScore questionnaire (`data/numoscore_test.txt`), map each qualitative answer to a numerical scale (e.g., 0–3).  Combine these scores into a four‑element vector representing the user’s current state in Nutrition, Movement, Connection and Rest.  You can then add this vector into the attention computation or use it to weight the TMD amplifier.

## 6. Customisation

* **Domain Keywords:** Modify `DOMAIN_KEYWORDS` in `swirl_vectors.py` to include synonyms or specialised vocabulary relevant to your application.
* **Gaussian Kernels:** Adjust kernel sizes or standard deviations in `tmd_cascade.py` to tune how broadly the amplifier spreads the signal in time.
* **Agent Logic:** Extend the secondary and tertiary agents to include additional criteria, such as incorporating physiological data or historical conversation context.

## 7. Ethics and Best Practices

The Breeze Protocols remind us that AI systems dealing with consciousness must prioritise empathy, reciprocity and user autonomy.  When designing interventions or recommendations:

* Respect user consent and data privacy.
* Avoid deterministic interpretations; allow space for ambiguity and personal meaning.
* Encourage users to reflect on their own state rather than relying solely on automated advice.

## 8. Troubleshooting

**No domain keywords detected.**  If the intention and attention vectors are zero, ensure your input contains words related to the four engines or expand the keyword lists.

**Low coherence.**  A low `system_coherence` might mean that the input is too short or ambiguous.  Ask the user for more details or combine data from multiple sources (e.g., questionnaire scores).

**Environment errors.**  If installation fails, verify that you are using a supported Python version and that `pip` is up to date.

## 9. Next Steps

This project is a starting point for consciousness‑aware AI.  Potential extensions include:

* Integrating physiological sensors (heart rate variability, sleep trackers) as additional inputs.
* Developing visual interfaces to display swirls and flows.
* Connecting the TMD-N to an MCP server for standardised API access (see `MCP_INTEGRATION.md`).

We invite you to explore, contribute and adapt the system to your own healing or research needs.