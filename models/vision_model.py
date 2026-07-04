from pathlib import Path
import ollama


def ask_llava(prompt, image_path=None):
    """
    Send a prompt (and optional image)
    to the LLaVA model.
    """

    message = {
        "role": "user",
        "content": prompt
    }

    if image_path:
        message["images"] = [str(image_path)]

    response = ollama.chat(
        model="llava",
        messages=[message]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parent.parent

    image_path = project_dir / "assets" / "sample.png"

    question = input("Ask about the image: ")

    answer = ask_llava(question, image_path)

    print("\nAI Response:\n")
    print(answer)