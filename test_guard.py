import unittest
from guard import eligible, verdict, prepare

def sample():
    r = [''] * 30
    r[0], r[5], r[15], r[19], r[20] = 'EX-12', 'Video', 'Chờ kiểm', '2027-01-09 20:30', 'Chưa lên lịch'
    return r

class Review(unittest.TestCase):
    def test_minor(self):
        self.assertEqual(verdict('minor', True), 'Đạt')
        self.assertEqual(verdict('minor', False), 'Chờ kiểm')
        self.assertEqual(verdict('material', True), 'Cần sửa')
        self.assertEqual(verdict('serious', True), 'Chặn')
        self.assertEqual(verdict('unknown', True), 'Chờ kiểm')

    def test_scope(self):
        r = sample()
        self.assertTrue(eligible(r))
        r[20] = 'Đã lên lịch'
        self.assertTrue(eligible(r))
        for key, value in [(20,'Đã đăng'),(20,'Đã gỡ'),(21,'posted'),(19,''),(17,'Từ chối'),(0,'')]:
            row = sample()
            row[key] = value
            self.assertFalse(eligible(row))

    def test_write(self):
        r = sample()
        r[16] = 'Team: giữ nguyên'
        p = prepare(7, r, r, 'minor', True, 'Đã kiểm')
        self.assertEqual(p['range'], "'Lịch nội dung'!P7:Q7")
        self.assertEqual(p['values'], [['Đạt', 'Team: giữ nguyên\n[RN] Đã kiểm']])
        for k in [0, 6, 11, 16, 20, 22]:
            fresh = r.copy()
            fresh[k] = 'changed'
            self.assertIsNone(prepare(7,r,fresh,'minor',True,'Đã kiểm'))
        r[15] = 'Chặn'
        self.assertIsNone(prepare(7,r,r,'minor',True,'Đã kiểm'))

    def test_repeat(self):
        r = sample()
        r[16] = 'Team\n[RN] old'
        self.assertEqual(prepare(4,r,r,'none',False,'new')['values'][0][1],'Team\n[RN] new')
        self.assertIsNone(prepare(4,r,r,'none',False,'old'))
