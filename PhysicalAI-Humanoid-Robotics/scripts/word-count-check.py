import re
import os
import glob

def count_words_in_file(file_path):
    """
    Count words in a markdown file, excluding code blocks and headers
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove markdown headers
    content = re.sub(r'^\s*#{1,6}.*$', '', content, flags=re.MULTILINE)
    # Remove code blocks
    content = re.sub(r'```[\s\S]*?```', '', content)
    # Remove inline code
    content = re.sub(r'`[^`]*`', '', content)
    # Remove HTML tags
    content = re.sub(r'<[^>]+>', '', content)
    # Remove image references
    content = re.sub(r'!\[.*?\]\(.*?\)', '', content)
    # Remove links but keep link text
    content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', content)

    # Count words (alphanumeric sequences)
    words = re.findall(r'\b\w+\b', content)
    return len(words)

def count_words_in_directory(directory_path):
    """
    Count words in all markdown files in a directory
    """
    total_words = 0
    file_counts = {}

    # Find all markdown files
    md_files = glob.glob(os.path.join(directory_path, "**/*.md"), recursive=True)

    for file_path in md_files:
        word_count = count_words_in_file(file_path)
        file_counts[file_path] = word_count
        total_words += word_count

    return total_words, file_counts

def validate_word_count(total_words, min_words=4000, max_words=6000):
    """
    Validate if total word count meets requirements
    """
    is_valid = min_words <= total_words <= max_words
    return {
        'total_words': total_words,
        'min_required': min_words,
        'max_allowed': max_words,
        'valid': is_valid,
        'status': 'PASS' if is_valid else 'FAIL',
        'message': f'Total words ({total_words}) {"meets" if is_valid else "does not meet"} requirements ({min_words}-{max_words})'
    }

def generate_word_count_report(directory_path):
    """
    Generate a detailed word count report
    """
    total_words, file_counts = count_words_in_directory(directory_path)

    print(f"Word Count Report for: {directory_path}")
    print("=" * 50)
    print(f"Total Words: {total_words}")
    print(f"Target Range: 4,000 - 6,000 words")
    print(f"Status: {'PASS' if 4000 <= total_words <= 6000 else 'FAIL'}")
    print()
    print("File Breakdown:")
    print("-" * 30)

    for file_path, count in file_counts.items():
        relative_path = os.path.relpath(file_path, directory_path)
        print(f"{relative_path:<50} : {count:>6} words")

    print()
    validation = validate_word_count(total_words)
    print(f"Validation: {validation['message']}")

    return validation

if __name__ == "__main__":
    # Count words in the ROS 2 book documentation
    validation_result = generate_word_count_report("docs/module-1")

    # Exit with error code if validation fails
    if not validation_result['valid']:
        exit(1)