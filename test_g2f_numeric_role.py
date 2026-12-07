# Apache-2.0. Made by MV2 of Munim, Inc. with AI agents.
"""The genotype matrix is found under both release spellings: 2024 "_numerical", 2026 "_numeric"."""
import unittest

import g2f_entry as G


class NumericRoleTest(unittest.TestCase):
    def test_2026_numeric_name(self):
        self.assertEqual(G.role_of("Training_Data/5_Genotype_Data_All_2014_2027_hybrids_2kSites_numeric.txt"),
                         "geno_numeric")

    def test_older_numerical_name(self):
        self.assertEqual(G.role_of("Training_Data/5_Genotype_Data_All_Years_numerical.txt"), "geno_numeric")

    def test_vcf_unchanged(self):
        self.assertEqual(G.role_of("Training_Data/5_Genotype_Data_All_2014_2027_hybrids_2kSites.vcf"), "vcf")

    def test_other_roles_unchanged(self):
        self.assertEqual(G.role_of("Training_Data/1_Training_Trait_Data_2014_2025.csv"), "trait")
        self.assertEqual(G.role_of("Testing_Data/1_Submission_Template_2026.csv"), "template")
        self.assertEqual(G.role_of("Training_Data/4_Training_Weather_Data_2014_2025_full_year.csv"), "weather")


if __name__ == "__main__":
    unittest.main()
