#!/usr/bin/env python3
import unittest
from check290_log import inspect


def nr(rc, stale=0):
    vals = [0] * 34
    vals[0], vals[24] = stale, rc
    return '1796844000000 X96_242 GPU_NR rc ms strips ... (rc < 0: CPU path used): ' + ' '.join(map(str, vals))


class LogTest(unittest.TestCase):
    def test_healthy(self):
        counts, issues = inspect(['1796844000000 stats ergpu=0,12,8/8 warm=0,4', nr(12), 'X96_217 SABRE_QUAD hook rc=1'])
        self.assertEqual(counts['er_frames'], 8)
        self.assertEqual(issues, [])

    def test_collision(self):
        counts, issues = inspect(['stats ergpu=-290,0,1/2', nr(-290, stale=12), 'X96_235 GPU_PRIO hook rc=-291'])
        self.assertEqual(len(issues), 3)
        self.assertIn('caller rc=-290', issues[1][1])

    def test_overwritten_last_rc(self):
        _, issues = inspect(['stats ergpu=0,15,7/8'])
        self.assertEqual(len(issues), 1)

    def test_warm_and_malformed(self):
        _, issues = inspect(['stats ergpu=0,15,1/1 warm=-290,0', 'X96_242 GPU_NR rc ms strips ...'])
        self.assertEqual(len(issues), 2)

    def test_since(self):
        counts, issues = inspect(['1796843999999 stats ergpu=-290,0,0/1', nr(0)], since_ms=1796844000000)
        self.assertEqual(counts['er_reports'], 0)
        self.assertEqual(issues, [])

    def test_stale_first_nr_rc(self):
        _, issues = inspect([nr(20, stale=-290)])
        self.assertEqual(issues, [])


if __name__ == '__main__':
    unittest.main()
