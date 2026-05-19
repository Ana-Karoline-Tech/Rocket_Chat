from unittest.mock import Mock, patch

from src.drivers.ollama_driver import OllamaDriver


def test_send_prompt_success_returns_response_text():
    driver = OllamaDriver(base_url="http://localhost:11434", model="phi3:mini")
    prompt = "Qual é a capital da França?"
    expected_payload = {
        "model": "phi3:mini",
        "prompt": prompt,
        "stream": False,
    }
    mocked_response = Mock()
    mocked_response.raise_for_status.return_value = None
    mocked_response.json.return_value = {"response": "Paris"}

    with patch("src.drivers.ollama_driver.requests.post", return_value=mocked_response) as mock_post:
        result = driver.send_prompt(prompt)

    assert result == "Paris"
    mock_post.assert_called_once_with(
        driver.endpoint,
        json=expected_payload,
        headers={"Content-Type": "application/json"},
    )
