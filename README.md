# Family Recipe Chatbot

A chatbot that answers questions about our own family recipes: 203 Tamil, Andhra and Nepali dishes from three home kitchens. We fine-tuned Mistral-7B-Instruct-v0.2 with QLoRA (4-bit quantization + LoRA) on a single Google Colab T4 GPU, and compared it with retrieval-augmented generation (RAG).

ESE 577 final project, Stony Brook University, by Ivana Frederic, Melchizede Kumar Pulivarthy and Ram Ghimire. Read the full [paper](Paper.pdf).

## Results

Multiple-choice accuracy on the held-out quizzes:

| Model | Test (203 questions) | Test subset (60 questions) |
|---|---|---|
| Base Mistral-7B-Instruct | 55.2% | 51.7% |
| Fine-tuned (QLoRA, augmented data) | 68.0% | 70.0% |
| **RAG (base model + top 3 recipes)** | **96.1%** | **98.3%** |

RAG was better at exact recipe facts, while fine-tuning better matched the short, informal family style.

![Training curves](outputs/training_curves.png)

## Example

> **How long should the rice, urad dal and fenugreek seeds be soaked for idli batter?**

| Model | Answer |
|---|---|
| Base | "Soak 1 part rice in 3 parts water for a minimum of 4 hours or preferably overnight..." (excerpt) |
| Fine-tuned | "Soak rice, urad dal and fenugreek seeds for 3 hours." |
| RAG | "The rice, urad dal, and fenugreek seeds should be soaked for 3 hours for idli batter." |

More side-by-side answers, including mistakes, are in [`outputs/chats.json`](outputs/chats.json).

## Repository layout

| Path | Contents |
|---|---|
| `recipe_chatbot_final.ipynb` | The full pipeline: data, training, evaluation, RAG and chat |
| `Dataset/` | Recipe book, training pairs and balanced quizzes |
| `Dataset before balancing/` | Earlier version of the quizzes, kept for comparison |
| `outputs/` | Metrics, sample chats, recipe embeddings and adapter configs |
| `Latex Code and files/` | Paper source and figures |

## Running it

The notebook is written for Google Colab with a GPU.

1. Create a folder named `ESE577_Project` in your Google Drive (`MyDrive/ESE577_Project`).
2. Copy these files from `Dataset/` directly into it:
   - `train_clean.jsonl`
   - `val_clean_balanced.json`
   - `test_clean_balanced.json`
   - `test60_clean_balanced.json`
   - `cooking_recipes_final.docx`
3. Add your Hugging Face token as a Colab secret named `HF_TOKEN`.
4. Open `recipe_chatbot_final.ipynb` in Colab, select a GPU runtime and run the cells in order.

The notebook installs what it needs in Colab. For other environments, the dependencies are listed in `requirements.txt`, but you will need to replace the Colab-specific Drive and secrets code.

The trained adapter weights are not included in this repository because they are too large for GitHub. Running the training section recreates them.
