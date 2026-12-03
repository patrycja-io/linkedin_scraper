"""End-to-end check for the optional AntiScam integration."""

import pytest

from linkedin_scraper import Person


def test_person_profile_text_is_scanned_by_antiscam():
    pytest.importorskip("antiscam")
    try:
        from antiscam import calculate_risk

        # Importing the real engine loads its trained classifier.
        from antiscam.ml import MODEL_PATH
    except FileNotFoundError as error:
        pytest.skip(f"Train the AntiScam model before this E2E test: {error}")

    if not MODEL_PATH.exists():
        pytest.skip("Train the AntiScam model before this E2E test")

    profile = Person(
        name="Alex Example",
        about=(
            "Prosimy o szybki przelew na nowy rachunek. "
            "Kliknij teraz aby uniknac blokady konta."
        ),
        driver=object(),
        get=False,
        scrape=False,
    )

    result = profile.analyze_scam_risk()

    assert profile.scam_assessment == result
    assert result == calculate_risk(
        "Alex Example\n"
        "Prosimy o szybki przelew na nowy rachunek. "
        "Kliknij teraz aby uniknac blokady konta."
    )
    assert result["status"] in {"LOW RISK", "MEDIUM RISK", "HIGH RISK"}
    assert 0 <= result["risk_score"] <= 100
    assert isinstance(result["reasons"], list)
