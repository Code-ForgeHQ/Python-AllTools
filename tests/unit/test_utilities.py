import hashlib

import pytest

from python_alltools.artificial_intelligence import PromptTemplate
from python_alltools.cybersecurity.hashing import hmac_sha256, sha256_file, verify_hmac_sha256
from python_alltools.machine_learning.metrics import classification_metrics
from python_alltools.mathematics.statistics import describe, variance
from python_alltools.visualization import bar_chart
from python_alltools.web_development import HTMLDocument, escape_text


def test_prompt_template_validates_fields():
    prompt = PromptTemplate("Summarize {topic} for {audience}.")
    assert prompt.variables == ("topic", "audience")
    assert prompt.render(topic="Python", audience="beginners") == "Summarize Python for beginners."
    with pytest.raises(ValueError):
        prompt.render(topic="Python")


def test_prompt_template_rejects_attribute_access():
    with pytest.raises(ValueError):
        PromptTemplate("{user.password}")


def test_classification_metrics():
    result = classification_metrics([1, 1, 0, 0], [1, 0, 1, 0])
    assert (result.true_positive, result.true_negative) == (1, 1)
    assert result.precision == 0.5
    assert result.recall == 0.5
    assert result.f1 == 0.5


def test_statistics():
    result = describe([1, 2, 3, 4])
    assert result["mean"] == 2.5
    assert result["median"] == 2.5
    assert variance([1, 2, 3], sample=True) == 1.0


def test_hash_and_hmac(tmp_path):
    target = tmp_path / "payload.txt"
    target.write_text("hello", encoding="utf-8")
    assert sha256_file(target) == hashlib.sha256(b"hello").hexdigest()
    digest = hmac_sha256(b"hello", b"secret")
    assert verify_hmac_sha256(b"hello", b"secret", digest)
    assert not verify_hmac_sha256(b"changed", b"secret", digest)


def test_html_escaping_and_document():
    assert escape_text('<script>"') == "&lt;script&gt;&quot;"
    html = HTMLDocument("A&B", "<p>safe content</p>").render()
    assert "<title>A&amp;B</title>" in html


def test_chart_spec_validation():
    chart = bar_chart(["A", "B"], [1, 2], title="Example")
    assert chart["chart_type"] == "bar"
    with pytest.raises(ValueError):
        bar_chart(["A"], [1, 2])
