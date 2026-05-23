"""Tests for CLI module."""

import pytest
from src.cli import build_parser


class TestCLI:

    def test_convert_command(self):
        parser = build_parser()
        args = parser.parse_args(["convert", "100", "USD", "EUR"])
        assert args.command == "convert"
        assert args.amount == 100.0
        assert args.from_currency == "USD"
        assert args.to_currency == "EUR"

    def test_rates_command(self):
        parser = build_parser()
        args = parser.parse_args(["rates", "USD"])
        assert args.command == "rates"
        assert args.currency == "USD"

    def test_rates_with_top(self):
        parser = build_parser()
        args = parser.parse_args(["rates", "EUR", "--top", "5"])
        assert args.top == 5

    def test_list_command(self):
        parser = build_parser()
        args = parser.parse_args(["list"])
        assert args.command == "list"

    def test_list_with_search(self):
        parser = build_parser()
        args = parser.parse_args(["list", "--search", "dollar"])
        assert args.search == "dollar"

    def test_refresh_flag(self):
        parser = build_parser()
        args = parser.parse_args(["convert", "100", "USD", "EUR", "--refresh"])
        assert args.refresh is True
