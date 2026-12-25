from src.llms.openai import llm
from src.models.route_indentifier import RouteIdentifier

classifier = llm.with_structured_output(RouteIdentifier, method="json_mode")

for q in ["hi there!", "Whats the weather in Delhi right now?", "What does chapter 2 of my document say"]:
    result = classifier.invoke(
        "Classify the question into 'index' (about the uploaded document), general (greeting/common sense), search (needs live web info)"
        f"Respond in JSON with one key 'route'. Question: {q}"
    )
    print(f"{q!r:50} -> {result.route}    ({type(result).__name__})")