import unittest

from domain.asset import Asset, AssetCategory, AssetMaturity


class AssetTests(unittest.TestCase):

    def test_create_smart_money_asset(self) -> None:
        smart_money = Asset(
            asset_id="smart_money_os",
            name="SmartMoneyOS",
            category=AssetCategory.SOFTWARE,
            purpose=(
                "Améliorer et automatiser les décisions d'investissement "
                "momentum de Julie."
            ),
            maturity=AssetMaturity.BUILDING,
            strategic_value_score=9,
            leverage_score=9,
            autonomy_score=3,
            resilience_score=5,
            maintenance_hours_per_month=6,
            risk_score=6,
            linked_objectives=[
                "replace_salary_with_systems",
                "build_wealth",
            ],
            linked_projects=["investing_system"],
            evidence=[
                "Le système calcule déjà des classements momentum.",
                "Le code est versionné et sauvegardé sur GitHub.",
            ],
            assumptions=[
                "Les règles produiront de meilleures décisions après validation.",
                "Une partie du système pourra devenir commercialisable.",
            ],
        )

        self.assertEqual(smart_money.name, "SmartMoneyOS")
        self.assertFalse(smart_money.is_self_sustaining)
        self.assertEqual(smart_money.leverage_efficiency, 1.5)

    def test_score_above_ten_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            Asset(
                asset_id="invalid_asset",
                name="Invalid Asset",
                category=AssetCategory.SOFTWARE,
                purpose="Tester la validation.",
                maturity=AssetMaturity.IDEA,
                leverage_score=11,
            )

    def test_financial_value_requires_currency(self) -> None:
        with self.assertRaises(ValueError):
            Asset(
                asset_id="financial_asset",
                name="Financial Asset",
                category=AssetCategory.FINANCIAL,
                purpose="Tester la devise.",
                maturity=AssetMaturity.OPERATIONAL,
                financial_value=10_000,
            )


if __name__ == "__main__":
    unittest.main()