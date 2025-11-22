import os
from langchain_community.chat_models import ChatOllama 
from prompt import summary_prompt

# Initialize LLM
llm = ChatOllama(model="llama3.2")


def read_file(file_path):
    """Read text content from a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        print(f"✓ Successfully read file: {file_path}")
        return content
    except FileNotFoundError:
        print(f"✗ Error: File not found - {file_path}")
        return None
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        return None


def save_summary(summary, output_path):
    """Save summary to a file"""
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            file.write(summary)
        print(f"✓ Summary saved to: {output_path}")
    except Exception as e:
        print(f"✗ Error saving summary: {e}")


def main():
    # File paths
    input_file = "file.txt"
    output_file = "summary.txt"
    
    
    
    # Read file
    text = read_file(input_file)
    if not text:
        return
    
   
    
    # Format the prompt with the text
    formatted_prompt = summary_prompt.format(text=text)
    
    # Invoke LLM
    response = llm.invoke(formatted_prompt)
    summary = response.content
    
    
    
    # Save summary
    save_summary(summary, output_file)
    
    print("Done!\n")


if __name__ == "__main__":
    main()