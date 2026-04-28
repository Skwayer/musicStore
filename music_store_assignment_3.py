from autogen import AssistantAgent, UserProxyAgent
import os

# =========================
# APPLICATION SUMMARY
# =========================
SYSTEM_SUMMARY = """
Music Heat Map Generator (MHMG)

Users can login or create profiles.
Sellers can login or create profiles.
Admins can view financial records and adjust selling fees for sales.
Admins provide accessory items for sell.
Sellers create posts for musical equipment and asking prices.
Users can set alerts for specific products if a Seller is selling a product that matches the Users specifications.
Sellers can purchase advertisements for the products they sell to be posted on the website.
Multiple Users can attempt to purchase products.
Sellers can ask for an added charge if multiple potential buyers are interested.
Payments are processed through external payment methods.
IoT alerts are generated for abnormal readings.
"""


# =========================
# TOOL FUNCTION (REQUIRED PATTERN)
# =========================
def simple_tool_add(a, b, c, d):
    return a + b + c + d


# =========================
# AGENTS
# =========================
diagram_agent = AssistantAgent(
    name="DiagramAgent",
    system_message="""
    Generate PlantUML use case, class, and sequence diagrams
    based on the provided healthcare system summary.
    """
)

code_agent = AssistantAgent(
    name="CodeAgent",
    system_message="""
    Generate executable Python code from the sequence diagrams.
    """
)

observer_agent = AssistantAgent(
    name="ObserverAgent",
    system_message="""
    Review outputs from other agents.
    Improve formatting, validate logic,
    and suggest corrections.
    """
)

user_proxy = UserProxyAgent(
    name="UserProxy",
    code_execution_config={"use_docker": False}
)


# =========================
# AGENT FUNCTIONS
# =========================
def generate_use_case_diagram(summary):
    prompt = f"""
    Generate a PlantUML use case diagram for this system:

    {summary}
    """
    response = diagram_agent.generate_reply(
        messages=[{"role": "user", "content": prompt}]
    )
    return response


def generate_class_diagram(summary):
    prompt = f"""
    Generate a PlantUML class diagram for this system:

    {summary}
    """
    response = diagram_agent.generate_reply(
        messages=[{"role": "user", "content": prompt}]
    )
    return response


def generate_sequence_diagram(summary):
    prompt = f"""
    Generate PlantUML sequence diagrams
    for product purchasing workflow.
    """
    response = diagram_agent.generate_reply(
        messages=[{"role": "user", "content": prompt}]
    )
    return response


def generate_python_code(sequence_diagram):
    prompt = f"""
    Generate executable Python code
    that implements this sequence diagram:

    {sequence_diagram}
    """
    response = code_agent.generate_reply(
        messages=[{"role": "user", "content": prompt}]
    )
    return response


def observe_and_refine(output_text):
    prompt = f"""
    Review this output and improve it:

    {output_text}
    """
    response = observer_agent.generate_reply(
        messages=[{"role": "user", "content": prompt}]
    )
    return response


# =========================
# MAIN PIPELINE
# =========================
def main():
    print("Generating Use Case Diagram...")
    use_case = generate_use_case_diagram(SYSTEM_SUMMARY)

    print("Observer reviewing use case...")
    reviewed_use_case = observe_and_refine(use_case)

    print("Generating Class Diagram...")
    class_diagram = generate_class_diagram(SYSTEM_SUMMARY)

    print("Generating Sequence Diagram...")
    sequence_diagram = generate_sequence_diagram(SYSTEM_SUMMARY)

    print("Generating Executable Code...")
    generated_code = generate_python_code(sequence_diagram)

    print("Observer reviewing code...")
    reviewed_code = observe_and_refine(generated_code)

    print("\n===== FINAL OUTPUT =====")
    print(reviewed_use_case)
    print(class_diagram)
    print(sequence_diagram)
    print(reviewed_code)

    print(f"Product purchase example: $500 Guitar, $20 processing fee, $40 multiple purchasers fee, $30 shipping and handling {simple_tool_add(5, 7)}")


if __name__ == "__main__":
    main()
