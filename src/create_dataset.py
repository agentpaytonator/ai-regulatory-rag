import json
from pathlib import Path

# Define file paths.
CORPUS_PATH = Path("data/processed/chunks_paragraph.jsonl")
OUTPUT_PATH = Path("data/training/examples.jsonl")

# Load the original paragraph-aware chunks.
with open(CORPUS_PATH, "r", encoding="utf-8") as file:
    chunks = [json.loads(line) for line in file if line.strip()]

# Create a dictionary mapping chunk IDs to their contents.
chunk_lookup = {
    chunk["chunk_id"]: chunk
    for chunk in chunks
}

print("Chunks loaded: ", len(chunks))


SYSTEM_PROMPT = (
    "Answer using only the provided evidence. "
    "Cite supporting source IDs in square brackets. "
    "If the evidence is insufficient, say: "
    "Insufficient evidence in the retrieved passages."
)

examples = []

def add_example(question, answer, chunk_ids):
    # Collect evidence from the original corpus.
    passages = []
    for chunk_id in chunk_ids:
        chunk = chunk_lookup[chunk_id]
        passages.append(
            f"Source ID: {chunk_id}\n"
            f"Text: {chunk['text']}"
        )

    # Combine the supporting passages.
    evidence = "\n\n---\n\n".join(passages)

    # Construct a conversational training example.
    example = {
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": (
                    f"Evidence:\n{evidence}\n\n"
                    f"Question:\n{question}"
                )
            },
            {
                "role": "assistant",
                "content": answer
            }
        ]
    }

    # Store the completed example
    examples.append(example)


add_example(
    question = "What are the characteristics of trustworthy AI?",
    answer = (
        "The characteristics are valid and reliable, "
        "safe, secure and resilient, accountable and transparent, "
        "explainable and interpretable, privacy-enhanced, "
        "and fair with harmful bias managed. [paragraph_17_1]"
    ),
    chunk_ids = ["paragraph_17_1"]
)

# Batch 1: AI RMF Purpose and Scope
add_example(
    question = "What is the goal of the AI RMF?",
    answer = (
        "The goal of the AI RMF is to help organizations "
        "manage AI risks and promote trustworthy and "
        "responsible development and use of AI systems. "
        "[paragraph_7_2]"
    ),
    chunk_ids = ["paragraph_7_2"]
)

add_example(
    question = "How does the AI RMF define risk?",
    answer = (
        "Risk is composite measure of the probability "
        "of an event occurring and the magnitude or "
        "degree of its consequences. "
        "[paragraph_9_1]"
    ),
    chunk_ids = ["paragraph_9_1"]
)

add_example(
    question = "Does the AI RMF prescribe risk tolerance?",
    answer = (
        "No. The AI RMF can be used to prioritze risk, "
        "but it does not prescribe risk tolerance. "
        "Risk tolerance depends on the organization, "
        "application, and context of use. "
        "[paragraph_12_1]"
    ),
    chunk_ids = ["paragraph_12_1"]
)

add_example(
    question = "Who is the primary audience of the AI RMF?",
    answer = (
        "The primary audience consists of AI actors "
        "who perform or manage the design, development, "
        "deployment, evaluation, and use of AI systems "
        "and drive AI risk management efforts. "
        "[paragraph_14_2]"
    ),
    chunk_ids = ["paragraph_14_2"]
)

add_example(
    question = "What are the 4 functions of the AI RMF Core?",
    answer = (
        "The 4 functions of the AI RMF Core are "
        "GOVERN, MAP, MEASURE, and MANAGE."
        "[paragraph_25_1]"
    ),
    chunk_ids = ["paragraph_25_1"]
)


# Batch 2: Trustworthy AI Characteristics
add_example(
    question = "What does reliability mean for an AI system?",
    answer = (
        "Reliability is the ability of a system to perform "
        "as required without failure over a specified time "
        "interval and under specified conditions. "
        "[paragraph_18_3]"
    ),
    chunk_ids=["paragraph_18_3"]
)

add_example(
    question = "How can the safe operation of AI systems be improved?",
    answer = (
        "Safe operation can be improved through responsible "
        "design, development, and deployment practices, "
        "clear information about responsible use, responsible "
        "decision-making, and documentation of risks based "
        "on empirical evidence of incidents. "
        "[paragraph_19_3]"
    ),
    chunk_ids=["paragraph_19_3"]
)

add_example(
    question = "How does security differ from resilience in AI systems?",
    answer = (
        "Resilience is the ability to return to normal "
        "function after an unexpected adverse event. "
        "Security includes resilience but also encompasses "
        "protocols for preventing, protecting against, "
        "responding to, and recovering from attacks. "
        "[paragraph_20_2]"
    ),
    chunk_ids=["paragraph_20_2"]
)

add_example(
    question = "What does transparency mean in the context of AI systems?",
    answer = (
        "Transparency refers to the extent to which information "
        "about an AI system and its outputs is available "
        "to individuals interacting with the system. "
        "Meaningful transparency provides information "
        "appropriate to the lifecycle stage and the "
        "individual's role or knowledge. "
        "[paragraph_20_3]"
    ),
    chunk_ids=["paragraph_20_3"]
)

add_example(
    question = "What is the difference between explainability and interpretability?",
    answer = (
        "Explainability addresses how an AI system made "
        "a decision, while interpretability addresses why "
        "the decision was made and its meaning or context "
        "to the user. "
        "[paragraph_22_1]"
    ),
    chunk_ids=["paragraph_22_1"]
)

add_example(
    question = "What are the three major categories of AI bias identified by NIST?",
    answer = (
        "The three major categories are systemic bias, "
        "computational and statistical bias, and "
        "human-cognitive bias. "
        "[paragraph_23_1]"
    ),
    chunk_ids=["paragraph_23_1"]
)


# Batch 3: GOVERN Function
add_example(
    question = "What type of organizational culture does the GOVERN function promote?",
    answer = (
        "The GOVERN function promotes a culture of risk "
        "management within organizations that design, "
        "develop, deploy, evaluate, or acquire AI systems. "
        "[paragraph_26_2]"
    ),
    chunk_ids = ["paragraph_26_2"]
)

add_example(
    question = "How does GOVERN align AI risk management with organizational priorities?",
    answer = (
        "GOVERN provides a structure for aligning AI risk "
        "management functions with organizational principles, "
        "policies, and strategic priorities. "
        "[paragraph_26_3]"
    ),
    chunk_ids = ["paragraph_26_3"]
)

add_example(
    question = "Why is GOVERN considered a cross-cutting function?",
    answer = (
        "GOVERN is integrated throughout AI risk management "
        "and enables the other functions. Governance activities, "
        "particularly compliance and evaluation, should be "
        "integrated into the other functions throughout "
        "the AI system lifecycle. "
        "[paragraph_27_1]"
    ),
    chunk_ids = ["paragraph_27_1"]
)

add_example(
    question = "What role does senior leadership play in AI governance?",
    answer = (
        "Senior leadership sets the tone for risk management "
        "within an organization and influences its "
        "organizational culture. "
        "[paragraph_27_1]"
    ),
    chunk_ids = ["paragraph_27_1"]
)

add_example(
    question = "How should organizations handle legal and regulatory requirements under GOVERN 1.1?",
    answer = (
        "Organizations should understand, manage, and "
        "document legal and regulatory requirements "
        "involving AI. "
        "[paragraph_27_2]"
    ),
    chunk_ids = ["paragraph_27_2"]
)


# Batch 4: MAP Function
add_example(
    question = "What is the primary purpose of the MAP function?",
    answer = (
        "The MAP function establishes the context "
        "needed to frame risks related to an AI system. "
        "[paragraph_29_2]"
    ),
    chunk_ids = ["paragraph_29_2"]
)

add_example(
    question = "How does the MAP function support the MEASURE and MANAGE functions?",
    answer = (
        "The MAP function provides contextual knowledge "
        "and identifies risks and contributing factors. "
        "Its outcomes form the basis for the MEASURE "
        "and MANAGE functions. "
        "[paragraph_30_1]"
    ),
    chunk_ids = ["paragraph_30_1"]
)

add_example(
    question = "What initial decision should the MAP function inform?",
    answer = (
        "The MAP function should inform an initial "
        "go/no-go decision about whether to design, "
        "develop, or deploy an AI system. "
        "[paragraph_30_3]"
    ),
    chunk_ids = ["paragraph_30_3"]
)

add_example(
    question = "What should be defined when categorizing an AI system under MAP 2.1?",
    answer = (
        "The specific tasks that the AI system will "
        "support and the methods used to implement "
        "those tasks should be defined. Examples include "
        "classifiers, generative models, and recommenders. "
        "[paragraph_31_2]"
    ),
    chunk_ids = ["paragraph_31_2"]
)

add_example(
    question = "How should human oversight be addressed under MAP 3.5?",
    answer = (
        "Processes for human oversight should be defined, "
        "assessed, and documented in accordance with "
        "organizational policies established through "
        "the GOVERN function. "
        "[paragraph_32_2]"
    ),
    chunk_ids = ["paragraph_32_2"]
)


# Batch 5: MEASURE Function
add_example(
    question = "What is the primary purpose of the MEASURE function?",
    answer = (
        "The MEASURE function uses quantitative, qualitative, "
        "or mixed-method approaches to analyze, assess, "
        "benchmark, and monitor AI risks and related impacts. "
        "[paragraph_33_1]"
    ),
    chunk_ids = ["paragraph_33_1"]
)

add_example(
    question = "How can independent review improve AI risk measurement?",
    answer = (
        "Independent review can improve the effectiveness "
        "of testing and help mitigate internal biases "
        "and potential conflicts of interest. "
        "[paragraph_33_2]"
    ),
    chunk_ids = ["paragraph_33_2"]
)

add_example(
    question = "How should AI risk measurements be prioritized under MEASURE 1.1?",
    answer = (
        "Measurement approaches and metrics should be "
        "selected starting with the most significant AI risks. "
        "Risks or trustworthiness characteristics that "
        "will not or cannot be measured should be documented. "
        "[paragraph_34_1]"
    ),
    chunk_ids = ["paragraph_34_1"]
)

add_example(
    question = "What should be monitored when an AI system is in production under MEASURE 2.4?",
    answer = (
        "The functionality and behavior of the AI system "
        "and its components identified during the MAP "
        "function should be monitored while in production. "
        "[paragraph_34_2]"
    ),
    chunk_ids = ["paragraph_34_2"]
)

add_example(
    question = "How should environmental impact be addressed under MEASURE 2.12?",
    answer = (
        "The environmental impact and sustainability of "
        "AI model training and management activities "
        "identified during the MAP function should be "
        "assessed and documented. "
        "[paragraph_35_2]"
    ),
    chunk_ids = ["paragraph_35_2"]
)


# Batch 6: MANAGE Function
add_example(
    question = "What is the primary purpose of the MANAGE function?",
    answer = (
        "The MANAGE function involves regularly allocating "
        "risk management resources to mapped and measured "
        "risks as defined by the GOVERN function. "
        "It includes planning responses to incidents, "
        "recovery, and communication. "
        "[paragraph_36_2]"
    ),
    chunk_ids = ["paragraph_36_2"]
)

add_example(
    question = "What risk response options are identified under MANAGE 1.3?",
    answer = (
        "Risk response options include mitigating, "
        "transferring, avoiding, or accepting risks. "
        "Responses to high-priority risks should be "
        "developed, planned, and documented. "
        "[paragraph_37_1]"
    ),
    chunk_ids = ["paragraph_37_1"]
)

add_example(
    question = "How should AI systems that perform inconsistently with their intended use be handled under MANAGE 2.4?",
    answer = (
        "Organizations should establish and apply mechanisms "
        "to supersede, disengage, or deactivate AI systems "
        "whose performance or outcomes are inconsistent "
        "with their intended use. Responsibilities for "
        "these actions should be assigned and understood. "
        "[paragraph_37_2]"
    ),
    chunk_ids = ["paragraph_37_2"]
)

add_example(
    question = "How should pre-trained models be monitored under MANAGE 3.2?",
    answer = (
        "Pre-trained models used for development should "
        "be monitored as part of the AI system's regular "
        "monitoring and maintenance activities. "
        "[paragraph_37_3]"
    ),
    chunk_ids = ["paragraph_37_3"]
)

add_example(
    question = "How should AI system incidents and errors be handled under MANAGE 4.3?",
    answer = (
        "Incidents and errors should be communicated "
        "to relevant AI actors, including affected "
        "communities. Processes for tracking, responding "
        "to, and recovering from incidents and errors "
        "should be followed and documented. "
        "[paragraph_38_1]"
    ),
    chunk_ids = ["paragraph_38_1"]
)


# Batch 7: Insufficient Evidence
INSUFFICIENT_EVIDENCE = (
    "Insufficient evidence in the retrieved passages."
)

add_example(
    question = "What is the exact cost of implementing an AI RMF hiring profile?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_38_2"]
)

add_example(
    question = "What percentage of an organization's annual budget must be allocated to AI risk management?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_38_3"]
)

add_example(
    question = "What is the minimum number of training samples required for an AI system?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_40_1"]
)

add_example(
    question = "What specific neural network architecture does NIST require for AI model development?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_40_2"]
)

add_example(
    question = "How many days must pass between consecutive TEVV assessments?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_41_1"]
)

add_example(
    question = "What specific certification must an AI vendor obtain before an organization can purchase its products?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_41_3"]
)

add_example(
    question = "How much GPU memory is required to train a seven-billion-parameter language model?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_42_2"]
)

add_example(
    question = "What is the maximum allowable inference latency in milliseconds for an AI chatbot?",
    answer = INSUFFICIENT_EVIDENCE,
    chunk_ids = ["paragraph_39_1"]
)

# Save all examples to a JSONL file
with open(OUTPUT_PATH, "w", encoding='utf-8') as file:
    for example in examples:
        file.write(
            json.dumps(example, ensure_ascii=False) + "\n"
        )

print("Examples created: ", len(examples))
print("Dataset saved to: ", OUTPUT_PATH)