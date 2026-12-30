import unittest

import pandas as pd
from matplotlib.figure import Figure

from bennchplot import Plot


class PlotTests(unittest.TestCase):
    def test_missing_python_timers(self):
        for missing in ('py_time_create', 'py_time_connect'):
            with self.subTest(missing=missing):
                data = pd.DataFrame({'py_time_create': [1], 'py_time_connect': [2]})
                with self.assertRaisesRegex(ValueError, 'Python timers'):
                    Plot('num_nodes', df=data.drop(columns=missing))

    def test_merge_legends_keeps_both_series_on_first_axis(self):
        first = Figure().subplots()
        second = first.twinx()
        first.plot([1, 2], label='simulation')
        second.plot([2, 3], label='memory')
        plot = Plot.__new__(Plot)
        plot.merge_legends(first, second)
        labels = [text.get_text() for text in first.get_legend().get_texts()]
        self.assertCountEqual(labels, ['simulation', 'memory'])
        self.assertIsNone(second.get_legend())

    def test_simple_axis_hides_only_top_and_right(self):
        axis = Figure().subplots()
        plot = Plot.__new__(Plot)
        plot.simple_axis(axis)
        visible = {key for key, spine in axis.spines.items() if spine.get_visible()}
        self.assertEqual(visible, {'left', 'bottom'})
        self.assertEqual(axis.xaxis.get_ticks_position(), 'bottom')
        self.assertEqual(axis.yaxis.get_ticks_position(), 'left')
