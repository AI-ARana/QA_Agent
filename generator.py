import uuid
import pandas as pd
import torch
from transformers import pipeline


# Initialize model: prefer GPU (device=0) else CPU (-1)

device = 0 if torch.cuda.is_available() else -1

try:
    print("🔄 Loading model 'google/flan-t5-small' ...")
    generator = pipeline(
        "text2text-generation",
        model="google/flan-t5-small",
        framework="pt",          # Force PyTorch backend
        device=device            # Use GPU if available
    )
    print(f"✅ Model loaded successfully on {'GPU' if device == 0 else 'CPU'}.")
    USE_LLM = True
except Exception as e:
    print("⚠️ LLM not available, falling back to rule-based generation.")
    print("Error:", e)
    USE_LLM = False



# Generate Test Cases (LLM or Rule-based fallback)

def generate_test_case(requirement_text, req_id):
    """
    Generate one or more test cases for a given requirement.
    Uses LLM (Flan-T5) if available, otherwise a rule-based generator.
    """
    if USE_LLM:
        prompt = f"Generate both positive and negative functional test cases for the following requirement:\n{requirement_text}"

        try:
            # Run on GPU with mixed precision (if CUDA available)
            if torch.cuda.is_available("cuda"):
                with torch.cuda.amp.autocast():
                    response = generator(prompt, max_length=200, num_return_sequences=1)
            else:
                response = generator(prompt, max_length=200, num_return_sequences=1)

            return [{
                "Test_ID": f"TC_{uuid.uuid4().hex[:6].upper()}",
                "Requirement_ID": f"REQ_{req_id}",
                "Requirement": requirement_text,
                "Generated_Case": response[0]["generated_text"]
            }]

        except Exception as e:
            print("⚠️ Error during LLM generation. Switching to rule-based fallback.")
            print("Error:", e)


    # Rule-based Fallback

    cases = []
    cases.append({
        "Test_ID": f"TC_{uuid.uuid4().hex[:6].upper()}",
        "Requirement_ID": f"REQ_{req_id}",
        "Requirement": requirement_text,
        "Generated_Case": "Positive scenario: Valid input → Expected success."
    })
