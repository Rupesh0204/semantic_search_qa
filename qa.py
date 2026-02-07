# qa.py
# Generates answers using T5 (manual generate - stable for Transformers v5)

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load tokenizer and model once
tokenizer = AutoTokenizer.from_pretrained("t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("t5-small")


def generate_answer(question, context_chunks):
    """
    Generates an answer using T5.

    Args:
        question (str)
        context_chunks (List[str])

    Returns:
        str: Generated answer
    """
    context = " ".join(context_chunks)

    prompt = f"question: {question} context: {context}"

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    outputs = model.generate(
        **inputs,
        max_length=100,
        do_sample=False
    )

    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return answer
