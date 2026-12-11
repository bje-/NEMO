# Copyright (C) 2026 Ben Elliston
#
# This file is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.

# NOTE: This is a consultation draft only. This file will be updated
# when the final report is issued.

"""CSIRO GenCost costs for 2026-27."""

from nemo import generators as tech

from .gencost import GenCost

# We use class names here that upset Pylint.
# pylint: disable=invalid-name, disable=duplicate-code


class GenCost2027(GenCost):
    """GenCost 2026-27 costs.

    Source:
    CSIRO GenCost 2026-27 draft report
    https://data.csiro.au/collections/collection/CIcsiro:44228
    """

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost.__init__(self, discount, coal_price, gas_price, ccs_price)

        # Fixed O&M (FOM) costs
        # Note: These are the same for all years (2030, 2040, 2050),
        # so we can set them once here.
        self.fixed_om_costs.update({
            tech.Black_Coal: 64.9,
            tech.CCGT: 36,
            tech.CCGT_CCS: 46,
            tech.CentralReceiver: 124.2,
            tech.Coal_CCS: 94.8,
            tech.Nuclear: 200,
            tech.OCGT: 17.4,
            tech.PV1Axis: 12,
            tech.Wind: 29,
            tech.WindOffshore: 175})

        # Variable O&M (VOM) costs
        # Likewise, these are the same for all years (2030, 2040, 2050).
        self.opcost_per_mwh.update({
            tech.Black_Coal: 4.7,
            tech.CCGT: 5,
            tech.CCGT_CCS: 8,
            tech.Coal_CCS: 8.9,
            # 10 GJ/MWh heat rate (36% efficiency), $1.10/GJ fuel cost
            tech.Nuclear: 5.3 + (10 * 1.1),
            tech.OCGT: 16.1,
            tech.WindOffshore: 0})


class GenCost2027_2030_CP(GenCost2027):
    """GenCost 2025-26 costs for 2030 (current policies)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw

        table[tech.Black_Coal] = 6293
        table[tech.CCGT] = 2261
        table[tech.CCGT_CCS] = 5900
        table[tech.CentralReceiver] = 6659
        table[tech.Coal_CCS] = 12067
        table[tech.Nuclear] = 9649
        table[tech.OCGT] = 2774
        table[tech.Behind_Meter_PV] = 1141
        table[tech.PV1Axis] = 1533
        table[tech.Wind] = 2891
        table[tech.WindOffshore] = 5484

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 716, 2: 467, 4: 331, 8: 259, 12: 238, 24: 217,
        }


class GenCost2027_2040_CP(GenCost2027):
    """GenCost 2025-26 costs for 2040 (current policies)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 5683
        table[tech.CCGT] = 1993
        table[tech.CCGT_CCS] = 5043
        table[tech.CentralReceiver] = 6640
        table[tech.Coal_CCS] = 11513
        table[tech.Nuclear] = 9485
        table[tech.OCGT] = 1817
        table[tech.Behind_Meter_PV] = 1107
        table[tech.PV1Axis] = 1294
        table[tech.Wind] = 2484
        table[tech.WindOffshore] = 5208

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 610, 2: 385, 4: 265, 8: 202, 12: 183, 24: 164,
        }


class GenCost2027_2050_CP(GenCost2027):
    """GenCost 2025-26 costs for 2050 (current policies)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 5699
        table[tech.CCGT] = 2002
        table[tech.CCGT_CCS] = 5095
        table[tech.CentralReceiver] = 6613
        table[tech.Coal_CCS] = 11644
        table[tech.Nuclear] = 9513
        table[tech.OCGT] = 1825
        table[tech.Behind_Meter_PV] = 993
        table[tech.PV1Axis] = 1092
        table[tech.Wind] = 2464
        table[tech.WindOffshore] = 5189

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 566, 2: 358, 4: 246, 8: 188, 12: 170, 24: 153,
        }


class GenCost2027_2030_NZE2050(GenCost2027):
    """GenCost 2025-26 costs for 2030 (Global NZE by 2050)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 6327
        table[tech.CCGT] = 2267
        table[tech.CCGT_CCS] = 5948
        table[tech.CentralReceiver] = 5192
        table[tech.Coal_CCS] = 12202
        table[tech.Nuclear] = 9702
        table[tech.OCGT] = 2782
        table[tech.Behind_Meter_PV] = 1108
        table[tech.PV1Axis] = 1225
        table[tech.Wind] = 2807
        table[tech.WindOffshore] = 5315

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 594, 2: 401, 4: 293, 8: 235, 12: 219, 24: 203,
        }


class GenCost2027_2040_NZE2050(GenCost2027):
    """GenCost 2025-26 costs for 2040 (Global NZE by 2050)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 5799
        table[tech.CCGT] = 2014
        table[tech.CCGT_CCS] = 4849
        table[tech.CentralReceiver] = 4135
        table[tech.Coal_CCS] = 11509
        table[tech.Nuclear] = 9679
        table[tech.OCGT] = 1834
        table[tech.Behind_Meter_PV] = 978
        table[tech.PV1Axis] = 956
        table[tech.Wind] = 2268
        table[tech.WindOffshore] = 4816

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 344, 2: 225, 4: 160, 8: 126, 12: 116, 24: 106,
        }


class GenCost2027_2050_NZE2050(GenCost2027):
    """GenCost 2025-26 costs for 2050 (Global NZE by 2050)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 5832
        table[tech.CCGT] = 2026
        table[tech.CCGT_CCS] = 4622
        table[tech.CentralReceiver] = 4019
        table[tech.Coal_CCS] = 11364
        table[tech.Nuclear] = 9734
        table[tech.OCGT] = 1845
        table[tech.Behind_Meter_PV] = 889
        table[tech.PV1Axis] = 807
        table[tech.Wind] = 2218
        table[tech.WindOffshore] = 4716

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 313, 2: 206, 4: 148, 8: 116, 12: 107, 24: 99,
        }


class GenCost2027_2030_NZEPost2050(GenCost2027):
    """GenCost 2025-26 costs for 2030 (Global NZE post 2050)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 6304
        table[tech.CCGT] = 2263
        table[tech.CCGT_CCS] = 5915
        table[tech.CentralReceiver] = 6670
        table[tech.Coal_CCS] = 12110
        table[tech.Nuclear] = 9667
        table[tech.OCGT] = 2776
        table[tech.Behind_Meter_PV] = 1101
        table[tech.PV1Axis] = 1493
        table[tech.Wind] = 2850
        table[tech.WindOffshore] = 5392

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 702, 2: 465, 4: 335, 8: 266, 12: 246, 24: 226,
        }


class GenCost2027_2040_NZEPost2050(GenCost2027):
    """GenCost 2025-26 costs for 2040 (Global NZE post 2050)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 5729
        table[tech.CCGT] = 2001
        table[tech.CCGT_CCS] = 4888
        table[tech.CentralReceiver] = 5386
        table[tech.Coal_CCS] = 11439
        table[tech.Nuclear] = 9563
        table[tech.OCGT] = 1824
        table[tech.Behind_Meter_PV] = 1024
        table[tech.PV1Axis] = 1179
        table[tech.Wind] = 2381
        table[tech.WindOffshore] = 4960

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 530, 2: 339, 4: 236, 8: 182, 12: 166, 24: 149,
        }


class GenCost2027_2050_NZEPost2050(GenCost2027):
    """GenCost 2025-26 costs for 2050 (Global NZE post 2050)."""

    def __init__(self, discount, coal_price, gas_price, ccs_price):
        """Construct a cost object."""
        GenCost2027.__init__(self, discount, coal_price, gas_price, ccs_price)
        table = self.capcost_per_kw
        table[tech.Black_Coal] = 5755
        table[tech.CCGT] = 2013
        table[tech.CCGT_CCS] = 4843
        table[tech.CentralReceiver] = 4658
        table[tech.Coal_CCS] = 11479
        table[tech.Nuclear] = 9606
        table[tech.OCGT] = 1833
        table[tech.Behind_Meter_PV] = 936
        table[tech.PV1Axis] = 949
        table[tech.Wind] = 2286
        table[tech.WindOffshore] = 4873

        table = self.totcost_per_kwh
        table[tech.Battery] = {
            1: 486, 2: 311, 4: 216, 8: 167, 12: 152, 24: 137,
        }
