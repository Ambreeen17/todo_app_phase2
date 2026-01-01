"""
TODO App - Unit Tests for Validator

Tests for input validation.

Coverage:
    - Title validation (required, length)
    - Priority validation (enum)
    - Status validation (enum)
    - Category validation (required, length)
    - Due date validation (format, past date)
    - Description validation (length)
"""

import pytest
from datetime import date, timedelta

from src.todo.core.validator import Validator
from src.todo.models.exceptions import ValidationError


class TestTitleValidation:
    """Tests for title validation."""

    def test_valid_title(self):
        """Test that valid titles pass."""
        Validator.validate_title("Valid Title")
        Validator.validate_title("A")
        Validator.validate_title("x" * 500)  # Exactly max length

    def test_empty_title(self):
        """Test that empty title fails."""
        with pytest.raises(ValidationError):
            Validator.validate_title("")

    def test_whitespace_only_title(self):
        """Test that whitespace-only title fails."""
        with pytest.raises(ValidationError):
            Validator.validate_title("   ")

    def test_title_too_long(self):
        """Test that title > 500 chars fails."""
        with pytest.raises(ValidationError):
            Validator.validate_title("x" * 501)

    def test_title_error_message(self):
        """Test that error message is clear."""
        with pytest.raises(ValidationError) as exc_info:
            Validator.validate_title("")
        assert "required" in str(exc_info.value).lower()


class TestPriorityValidation:
    """Tests for priority validation."""

    def test_valid_priorities(self):
        """Test that valid priorities pass."""
        Validator.validate_priority("High")
        Validator.validate_priority("Medium")
        Validator.validate_priority("Low")

    def test_invalid_priority(self):
        """Test that invalid priority fails."""
        with pytest.raises(ValidationError):
            Validator.validate_priority("Urgent")

    def test_priority_case_sensitive(self):
        """Test that priority is case-sensitive."""
        with pytest.raises(ValidationError):
            Validator.validate_priority("high")  # lowercase

    def test_priority_error_message(self):
        """Test that error message shows valid options."""
        with pytest.raises(ValidationError) as exc_info:
            Validator.validate_priority("Invalid")
        assert "High" in str(exc_info.value)
        assert "Medium" in str(exc_info.value)
        assert "Low" in str(exc_info.value)


class TestStatusValidation:
    """Tests for status validation."""

    def test_valid_statuses(self):
        """Test that valid statuses pass."""
        Validator.validate_status("pending")
        Validator.validate_status("completed")

    def test_invalid_status(self):
        """Test that invalid status fails."""
        with pytest.raises(ValidationError):
            Validator.validate_status("active")

    def test_status_case_sensitive(self):
        """Test that status is case-sensitive."""
        with pytest.raises(ValidationError):
            Validator.validate_status("Pending")  # uppercase


class TestCategoryValidation:
    """Tests for category validation."""

    def test_valid_category(self):
        """Test that valid category passes."""
        Validator.validate_category("Work")
        Validator.validate_category("My Category")
        Validator.validate_category("x" * 50)  # Exactly max length

    def test_empty_category(self):
        """Test that empty category fails."""
        with pytest.raises(ValidationError):
            Validator.validate_category("")

    def test_category_too_long(self):
        """Test that category > 50 chars fails."""
        with pytest.raises(ValidationError):
            Validator.validate_category("x" * 51)


class TestDueDateValidation:
    """Tests for due date validation."""

    def test_valid_future_date(self):
        """Test that future date passes."""
        future = (date.today() + timedelta(days=1)).isoformat()
        Validator.validate_due_date(future)

    def test_today_date(self):
        """Test that today's date passes."""
        today = date.today().isoformat()
        Validator.validate_due_date(today)

    def test_past_date(self):
        """Test that past date fails."""
        past = (date.today() - timedelta(days=1)).isoformat()
        with pytest.raises(ValidationError):
            Validator.validate_due_date(past)

    def test_invalid_date_format(self):
        """Test that invalid format fails."""
        with pytest.raises(ValidationError):
            Validator.validate_due_date("01-01-2025")  # Wrong format

        with pytest.raises(ValidationError):
            Validator.validate_due_date("2025/01/01")  # Wrong format

    def test_due_date_error_message(self):
        """Test that error message indicates format."""
        with pytest.raises(ValidationError) as exc_info:
            Validator.validate_due_date("invalid")
        assert "YYYY-MM-DD" in str(exc_info.value)


class TestDescriptionValidation:
    """Tests for description validation."""

    def test_valid_description(self):
        """Test that valid descriptions pass."""
        Validator.validate_description("")
        Validator.validate_description("A description")
        Validator.validate_description("x" * 2000)  # Exactly max length

    def test_description_too_long(self):
        """Test that description > 2000 chars fails."""
        with pytest.raises(ValidationError):
            Validator.validate_description("x" * 2001)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
