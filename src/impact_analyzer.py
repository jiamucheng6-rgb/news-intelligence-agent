def analyze_impact(news_item: dict, tags: list[str]) -> dict:
    """
    Return a short impact analysis based mainly on the news text itself.
    """
    title = news_item.get("title", "").strip() or "This development"
    content = news_item.get("content", "").strip()
    source = news_item.get("source", "").strip()
    published_at = news_item.get("published_at", "").strip()

    title_text = title.lower()
    content_text = content.lower()
    normalized_tags = set(tags)

    event_keywords = {
        "obituary_public_figure": [
            "dies",
            "died",
            "death",
            "tribute",
            "aged ",
            "presenter",
            "broadcaster",
            "singer",
            "actor",
            "actress",
            "public figure",
        ],
        "politics_governance": ["minister", "government", "policy", "election", "prime minister"],
        "safety_crime": ["arrested", "murder", "killed", "police", "victim", "attack"],
        "business_market": ["market", "bank", "company", "business", "stock", "finance"],
        "science_technology": ["ai", "artificial intelligence", "llm", "research", "scientist", "technology"],
        "society_public_attention": ["school", "health", "community", "family", "public", "social"],
    }

    tag_signals = {
        "obituary_public_figure": {"Society"},
        "politics_governance": {"Politics", "World"},
        "safety_crime": {"Security"},
        "business_market": {"Business"},
        "science_technology": {"AI", "Science"},
        "society_public_attention": {"Society", "Sports"},
    }

    scores = {event_type: 0 for event_type in event_keywords}

    for event_type, keywords in event_keywords.items():
        for keyword in keywords:
            if keyword in title_text:
                scores[event_type] += 3
            if keyword in content_text:
                scores[event_type] += 1

    for event_type, related_tags in tag_signals.items():
        for tag in related_tags:
            if tag in normalized_tags:
                scores[event_type] += 1

    context_bits = []
    if source:
        context_bits.append(f"reported by {source}")
    if published_at:
        context_bits.append(f"published on {published_at}")
    context = ""
    if context_bits:
        context = " " + ", ".join(context_bits) + "."

    max_score = max(scores.values()) if scores else 0
    primary_event_type = max(scores, key=scores.get) if max_score > 0 else "general_fallback"

    # Low-confidence cases should stay conservative instead of forcing a strong reading.
    if max_score < 3:
        primary_event_type = "general_fallback"

    if primary_event_type == "obituary_public_figure":
        return {
            "why_it_matters": (
                f"{title} matters because the death of a public figure can draw wide public "
                f"attention and prompt reflection on their cultural influence and legacy.{context}"
            ),
            "possible_impact": (
                "Possible impact: tributes, sustained media coverage, and a broader public "
                "response shaped by the person's legacy and audience reach."
            ),
        }

    if primary_event_type == "politics_governance":
        return {
            "why_it_matters": (
                f"{title} matters because it could influence political judgment, public trust, "
                f"or the direction of policy debate.{context}"
            ),
            "possible_impact": (
                "Possible impact: stronger public reaction, pressure on leaders, and follow-on "
                "changes in messaging or policy priorities."
            ),
        }

    if primary_event_type == "safety_crime":
        return {
            "why_it_matters": (
                f"{title} matters because serious safety or crime stories can quickly shape "
                f"public concern and demands for accountability.{context}"
            ),
            "possible_impact": (
                "Possible impact: continued media attention, legal or police action, and "
                "stronger calls for answers from authorities."
            ),
        }

    if primary_event_type == "business_market":
        return {
            "why_it_matters": (
                f"{title} matters because it may affect market expectations, business strategy, "
                f"or confidence among investors and customers.{context}"
            ),
            "possible_impact": (
                "Possible impact: market reaction, strategy changes, and closer attention from "
                "investors, regulators, or competitors."
            ),
        }

    if primary_event_type == "science_technology":
        return {
            "why_it_matters": (
                f"{title} matters because it points to how science or technology developments "
                f"could influence real-world decisions, capabilities, or risks.{context}"
            ),
            "possible_impact": (
                "Possible impact: wider adoption in some areas, more scrutiny in others, and "
                "follow-up discussion about oversight or practical use."
            ),
        }

    if primary_event_type == "society_public_attention":
        return {
            "why_it_matters": (
                f"{title} matters because it may shape public attention and how people view a "
                f"broader social issue or community concern.{context}"
            ),
            "possible_impact": (
                "Possible impact: wider public discussion, more media focus, and pressure on "
                "institutions to respond or explain."
            ),
        }

    return {
        "why_it_matters": (
            f"{title} matters because it signals a development worth watching as more facts "
            f"and reactions emerge.{context}"
        ),
        "possible_impact": (
            "Possible impact: further reporting, closer attention from stakeholders, and "
            "decisions shaped by how the story develops."
        ),
    }
