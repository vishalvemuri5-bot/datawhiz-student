import re
from datetime import datetime


# Company knowledge base
knowledge_base = [
    {
        "title": "Leave Policy",
        "content": (
            "Employees receive 12 sick leaves and 18 annual leaves every year. "
            "Leave requests should be submitted to the manager at least two days "
            "before the planned leave, except in emergencies."
        )
    },
    {
        "title": "Work From Home Policy",
        "content": (
            "Employees may work from home two days per week with manager approval. "
            "Employees must remain available during working hours and attend "
            "scheduled meetings."
        )
    },
    {
        "title": "Office Working Hours",
        "content": (
            "The standard working hours are from 9:00 AM to 6:00 PM, Monday to Friday. "
            "Employees receive a one-hour lunch break."
        )
    },
    {
        "title": "IT Support",
        "content": (
            "For computer, software, password, or internet problems, employees should "
            "contact the IT support team at it-support@company.com."
        )
    },
    {
        "title": "Password Policy",
        "content": (
            "Company passwords must contain at least eight characters, including "
            "one uppercase letter, one lowercase letter, one number, and one symbol. "
            "Passwords should not be shared with anyone."
        )
    },
    {
        "title": "Salary Payment",
        "content": (
            "Employee salaries are deposited into registered bank accounts on the "
            "last working day of every month."
        )
    },
    {
        "title": "Performance Review",
        "content": (
            "Performance reviews are conducted twice a year. Employees discuss their "
            "goals, achievements, strengths, and areas for improvement with their manager."
        )
    },
    {
        "title": "Company Mission",
        "content": (
            "Our company builds simple, reliable, and affordable technology products "
            "that help people and businesses work more efficiently."
        )
    }
]


def clean_words(text):
    """Convert text into a set of lowercase words."""
    return set(re.findall(r"\b[a-zA-Z0-9]+\b", text.lower()))


def search_knowledge_base(user_question):
    """Find documents that have the most matching words."""
    question_words = clean_words(user_question)
    results = []

    for document in knowledge_base:
        document_words = clean_words(
            document["title"] + " " + document["content"]
        )

        matching_words = question_words.intersection(document_words)
        score = len(matching_words)

        if score > 0:
            results.append({
                "title": document["title"],
                "content": document["content"],
                "score": score,
                "matching_words": matching_words
            })

    results.sort(key=lambda item: item["score"], reverse=True)
    return results


def answer_question(user_question):
    """Create an answer using the best matching company document."""
    results = search_knowledge_base(user_question)

    if not results:
        return (
            "I could not find this information in the company knowledge base.\n"
            "Please contact HR or your manager."
        )

    best_result = results[0]

    if best_result["score"] < 2:
        return (
            "I found only limited information about this question.\n"
            "Please contact HR or your manager for confirmation."
        )

    answer = (
        f"According to the company knowledge base:\n\n"
        f"{best_result['content']}\n\n"
        f"Source: {best_result['title']}"
    )

    return answer


def show_documents():
    """Display all available knowledge-base documents."""
    print("\nAvailable company documents:")
    print("-" * 40)

    for number, document in enumerate(knowledge_base, start=1):
        print(f"{number}. {document['title']}")

    print()


def add_document():
    """Allow the user to add a new document."""
    print("\nAdd a new company document")

    title = input("Document title: ").strip()
    content = input("Document content: ").strip()

    if title == "" or content == "":
        print("Title and content cannot be empty.")
        return

    knowledge_base.append({
        "title": title,
        "content": content
    })

    print("Document added successfully.")


def chat():
    """Start the CompanyGPT chat."""
    print("\n" + "=" * 60)
    print("                 CompanyGPT")
    print("        Intelligent Enterprise Knowledge Assistant")
    print("=" * 60)

    print("\nAsk questions about company policies.")
    print("Type 'documents' to view documents.")
    print("Type 'add' to add a document.")
    print("Type 'exit' to close the program.")

    while True:
        print()
        user_question = input("You: ").strip()

        if user_question.lower() == "exit":
            print("CompanyGPT: Goodbye!")
            break

        if user_question.lower() == "documents":
            show_documents()
            continue

        if user_question.lower() == "add":
            add_document()
            continue

        if user_question == "":
            print("CompanyGPT: Please enter a question.")
            continue

        answer = answer_question(user_question)``

        print("\nCompanyGPT:")
        print(answer)


def main():
    print("System started at:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    chat()


main()