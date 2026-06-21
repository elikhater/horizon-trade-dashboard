import math

def calculate_anomaly_and_story(country, iso3, hs_code, hs_desc, import_val, export_val, hist_import_avg, hist_export_avg):
    """
    Analyzes trade variations using delta shifts compared to historical baselines
    and dynamically compiles natural language crisis stories.
    """
    # Calculate percentage changes compared to historical averages
    import_delta = ((import_val - hist_import_avg) / hist_import_avg) * 100 if hist_import_avg > 0 else 0
    export_delta = ((export_val - hist_export_avg) / hist_export_avg) * 100 if hist_export_avg > 0 else 0
    
    # Financial net impact arbitrage computation
    net_impact = (export_val - import_val) - (hist_export_avg - hist_import_avg)
    
    # Categorization Rules Engine
    if export_delta <= -50.0 or import_delta >= 150.0:
        category = "Crisis"
    elif import_delta >= 40.0 or export_delta >= 40.0:
        category = "Surge"
    else:
        category = "Normal"
        
    # Natural Language Short Story Generator Engine
    story = ""
    if category == "Crisis":
        if export_delta < 0 and import_delta > 0:
            story = f"A hidden crisis is unfolding inside {country}: Raw components are rushing in (+{import_delta:.1f}%), while outward shipments have slammed onto the brakes ({export_delta:.1f}%)."
        else:
            story = f"Severe macro disruption detected in {country}. Outward manufacturing corridors for {hs_desc} have dropped by {abs(export_delta):.1f}%, causing immediate trade friction."
    elif category == "Surge":
        story = f"{country} is experiencing an unexpected logistics supply surge in {hs_desc}. Local stock volumes have advanced (+{import_delta:.1f}%), indicating aggressive stock positioning."
    else:
        story = f"Trade flow patterns for {country} are behaving within normal seasonal bounds."

    return {
        "id": f"anomaly-{iso3.lower()}-{hs_code}",
        "country_name": country,
        "country_iso3": iso3,
        "commodity_code": hs_code,
        "commodity_description": hs_desc,
        "import_change_percent": round(import_delta, 2),
        "export_change_percent": round(export_delta, 2),
        "net_impact_usd": round(net_impact, 2),
        "crisis_hook": story,
        "category": category
    }