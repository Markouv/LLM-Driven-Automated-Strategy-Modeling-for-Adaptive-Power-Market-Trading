"""Explicit source-rule alignments under Kov's revised (non-deduplicated) metric."""

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace

import json
import re
Path = _workspace.WorkspacePath

OUT=_workspace.WorkspacePath(_workspace.resolve_path('code/rule_parsing/results/coverage/current'))
S=json.loads((OUT/'source_instances.json').read_text())
G=json.loads((OUT/'source_groups.json').read_text())
R={'metric':'same-source-rule correct coverage; no reference deduplication',
   'reviewed_documents':[], 'matches':[], 'review_notes':[], 'unresolved':[]}

def add(doc,refs,units,reason):
    refs=[int(x) for x in refs.split(',')] if isinstance(refs,str) else refs
    if isinstance(units,str):units=units.split()
    for n in refs:
        rid=doc+f'::R{n:03d}'
        assert rid in S['references'],rid
        for uid in units:
            if '::' not in uid:uid=doc+'::'+uid
            assert uid in S['units'],uid
            R['matches'].append({'reference':rid,'model':S['units'][uid]['model'],
                                 'alternatives':[[uid]],'reason':reason})

def group(doc,n,refs,exclude=()):
    g=G[doc+f'::S{n:03d}']
    add(doc,refs,[u for u in g['units'] if u.split('::')[1] not in exclude],
        '按具体原文规则对应，沿用人工yes；共同的核验依据：'+g['reason'])

def groups(doc, table):
    for row in table.splitlines():
        if not row.strip():continue
        a,b=row.split(':');group(doc,int(a),b)

def where(doc,n,refs,pattern):
    g=G[doc+f'::S{n:03d}']
    chosen=[u for u in g['units'] if re.search(pattern,json.dumps(S['units'][u]['generated'],ensure_ascii=False),re.I)]
    assert chosen,(doc,n,refs,pattern)
    add(doc,refs,chosen,'同一具体原文规则，依据记录实际表达的分支筛选：'+g['reason'])

# Keep earlier confirmed full matches, preserving their AND bundles. They are
# sufficient evidence under the newly relaxed rule-source criterion as well.
for name in ['parent_review','pjm_review','shanxi_review']:
    old=json.loads((OUT/(name+'.json')).read_text())
    R['matches'].extend(old['matches'])
    for eq in old.get('reference_equivalence_groups',[]):
        # Propagate equivalent reference evidence, but retain every denominator row.
        original=list(R['matches'])
        for m in original:
            if m['reference'] in eq['members']:
                for ref in eq['members']:
                    if ref!=m['reference']:
                        R['matches'].append(dict(m,reference=ref,reason='旧审查已确认同一具体规则，保留参照重复行：'+eq['reason']))

d='pjm_m10_clean'
groups(d,'''1:1
3:2
4:3
5:5
6:7
7:6
9:4
10:8
11:10
12:56
13:23
17:25
18:27,30
19:28
21:32
23:34
24:35
25:20,51
26:20,51
27:12,13
28:15,50
30:11,55
32:40
34:42
36:4
37:46
40:16
41:16
42:18,19
43:17
44:56
51:50
53:48
59:45,54
63:9
64:6,7
65:4
67:10
68:10,56
69:12
70:14
71:18,19
72:18,19
73:21
74:22
75:37,38,39,57
78:3
79:11,55
81:23,32
82:27,30
83:10,34,35,56
84:47
87:47,48
88:5,6,7
90:10,56
92:27
93:32
94:34
96:51
98:10,56''')
group(d,31,'26,33,36,49',exclude=('grok.E30.v3','grok.E36.v3','grok.E40.v3'))
group(d,52,'26,33,49')
group(d,52,'36',exclude=('qwen.E6.v3',))
group(d,35,'41,42,43,44,53',exclude=('claude.E28.v3','claude.E29.v3','deepseek.E16.v3','deepseek.I17.v3'))
add(d,'41','claude.E28.v3 deepseek.E16.v3','同一一级备用10分钟响应规则。')
add(d,'42','claude.E29.v3','同一三十分钟备用响应规则。')
add(d,'1','gemini.O1.v3 grok.O1.v3','综合收入记录中明确包含同一日前出清量价结算规则。')
add(d,'2,3','grok.O1.v3','综合收入记录中明确包含同一备用/调频市场服务价值规则。')
add(d,'43,44,53','grok.E43.v3 grok.E44.v3 grok.E45.v3','相同产品到服务层级规则，具体产品条款可对应GPT合并记录。')
add(d,'26,49','grok.E30.v3','同一计划停运容量不得报价的原文规则。')
add(d,'33,49','grok.E36.v3','同一维修停运容量不得报价的原文规则。')
add(d,'36,49','grok.E40.v3','同一非计划停运容量不得报价的原文规则。')
add(d,'47','claude.I19.v3 claude.I20.v3 claude.I21.v3','同一eDART报告能力及有效降容原文规则。')
R['reviewed_documents'].append(d)

d='pjm_m11_clean_part1'
groups(d,'''1:1
2:2,3
3:4
4:5
5:7
6:8
7:12,36
8:11,33,34
10:37,40
11:41,117
12:26,109
13:106
14:78
15:59
16:65
17:60,75
18:53
19:54,104,124
20:79
21:69,106
22:82,116
23:71,121
24:9
27:100,123
28:101
29:91
30:45,47,48
31:44
32:11,33,34
34:76,113
35:54
36:70
37:20,21
38:21
39:5
40:7,95
41:105
42:6
45:109
49:69,106,108
50:17
52:126
53:92,120
55:80,81,114
56:63,68
57:4
58:1,2,3
59:10,11,12
60:8
61:10
62:11,12,32,33,36
63:17
64:61,64
65:69,78,106
66:19,20
67:43
68:122
69:102
70:103
71:105
72:69,106
74:107,108
75:49,50,51,52,87,88,90,125
76:83
77:10,11,12
78:20,21
79:54,104,124
81:11,12,32,33,34,36
82:21
83:54,104,124
84:37,38,41,42,65,117
85:22
86:25,76,113
87:82,116
88:11,33
89:12,36
90:21
91:26,109
92:55,126
93:104,124''')
where(d,9,'14',r'capability|Service Cost')
where(d,9,'15',r'mileage|Service Cost')
where(d,25,'55',r'14:15')
where(d,25,'56',r'hourly|operating hour')
where(d,25,'57',r'half.hour|availability')
group(d,25,'126')
where(d,26,'66',r'pass')
where(d,26,'67,118',r'fail')
where(d,26,'80',r'self.schedul')
add(d,'70,80,120','grok.I6.v3','综合记录实际写明固定发电排除、ELR零LOC及自安排排序零价三条规则。')
add(d,'85','claude.E27.v3','同一最高排序价设定RMCP规则。')
add(d,'86','claude.E26.v3','同一里程价及容量价分解规则。')
group(d,54,'49,50,51,52,125')
add(d,'23,110','deepseek.E11.v3','同一物理输电潮流约束。')
add(d,'23,24,25,30','qwen.E9.v3','综合记录实际列出物理输电、备用需求及不可变辅助服务指派。')
R['reviewed_documents'].append(d)

d='pjm_m12_clean'
groups(d,'''2:4
6:5
7:26,45
8:82
9:14,15,75
10:16
11:11,12
12:35
13:26,45
15:24
17:51,52,53
18:27,28,30,32
19:30,31
20:33,34,40
22:59
23:59,71
24:63
25:64
29:46
30:54
31:5,6
33:41
34:42
35:68
36:69,85
37:71
38:13
40:56
41:80
44:73
46:35,36
48:60
49:61
50:23
51:20,55,77
52:1
53:2
54:26,45
55:66,67,71
57:1,2,4
59:57,81
61:9
63:83
66:63,64
67:10
69:21
70:55,77,79
72:7
73:26,45,46
75:38
76:37
77:34
78:33,40,44,74
79:19,76
80:14,15,75
84:22,73,78
85:1
86:5
87:3
88:8,70,84
89:43
90:42
92:9,10
93:56,58
95:37,38''')
add(d,'62','claude.I24.v3 seed.E22.v3','同一非逆变器混合资源应急最小出力分支。')
add(d,'64,65','grok.I5.v3 grok.I5.v2','混合资源模式申报及间歇资源限发的同一具体原文规则。')
add(d,'72','claude.I19.v3 qwen.I3.v3 deepseek.I7.v3 deepseek.I11.v3','同一多服务共享物理出力/余量的原文能力限制。')
group(d,58,'47,48,49',exclude=('deepseek.E5.v3',))
group(d,58,'50')
add(d,'43','claude.E4.v3 grok.E4.v3 grok.E4.v1','同一提高认证调频能力须通过一次测试的原文规定。')
R['reviewed_documents'].append(d)

d='pjm_m11_clean_part2'
groups(d,'''1:10,11
2:8,9
3:20,78
4:21,79
5:12,14
6:13
7:16
8:10,17
9:50,90,93,94
10:50,90,91,93,94
11:51,90,93
12:51,90,91,93
13:52,90,93
14:52,90,91,93
15:53
16:54,55,95
17:26
18:40,41,42,100
19:44,101
20:64,105
21:64,105
22:64,105
23:65,103
24:61
25:60,96
26:97
27:60,96
28:60,96
29:60,96
30:58
31:58
32:62,99
37:73,91
38:68,109
39:69,109
40:73,74,91
41:27,113
42:46
43:47
44:39,48
45:49
46:18,75,110
47:22,80,112
48:22,81,112
49:86,117
50:86
53:70,71
54:50,90,93,94
55:33
57:82
59:83
61:23,67,106,107,108
62:23,67,106,107,108
63:23,67,106,107,108
64:11
65:25,38
66:24,88
67:29,30,92
68:34,35
69:15,45
70:24,88
72:98
73:87
74:87
77:92
78:92
79:50,90,93,94
81:93
82:93
84:17
87:104
89:24,88
90:24,88
91:24,88
92:57
96:11
102:56
103:54,55,95
104:1
105:2
106:3
108:19,76
109:21,79
110:64,105
111:7
112:12,13,14
114:18,19,75,76,77,110,111
115:24,88
116:91
117:53,54,55,56,95
118:15,40,41,42,43,44,45,100,101,102
119:46,47
120:58,60,96
121:68,69,70,73,74,109
123:50,93
124:24,88,98
125:34,35
126:23,67,105,106,107,108
128:116
129:59
130:1,4
131:2,5
132:3,6
133:10,11,17
134:9
135:1,2,3,4,5,6
136:27,113
137:50,90,93,94
138:51,90,93
139:28
140:88,89,113
142:1,2,3
144:8
145:26
146:28,31,32
148:50,90,94
149:50,90,91,94
151:113
152:27,113
153:34,35,92
154:12
155:14
156:11
157:27,113
158:26
160:54,55,95
163:52,90,93
164:51,91,93
165:4,5,6
167:86
168:87
170:50,91,94
171:51,90,91,93''')
add(d,'4','gemini.O4.v3 grok.O1.v3 deepseek.O2.v3','同一实时同步备用价量结算规则，保留原人工正确判定。')
add(d,'5','gemini.O5.v3 grok.O2.v3 deepseek.O2.v3','同一实时非同步备用价量结算规则。')
add(d,'6','gemini.O6.v3 grok.O3.v3 deepseek.O2.v3','同一实时二级备用价量结算规则。')
add(d,'1','grok.O1.v3','同一综合记录明确包括日前同步备用。')
add(d,'2','grok.O2.v3','同一综合记录明确包括日前非同步备用。')
add(d,'3','grok.O3.v3','同一综合记录明确包括日前二级备用。')
where(d,119,'39,48,114',r'65|supersede')
where(d,119,'49',r'within operating hour')
where(d,139,'25,38',r'ineligible|not eligible')
R['reviewed_documents'].append(d)

d='pjm_m15_clean_part1'
groups(d,'''1:1,2,3,93
2:1
3:2,51
4:3
5:81,82
6:5
7:6
8:10
10:19
11:18
12:47,91
14:81
15:82
16:3,92
17:4,5,93
18:45,102
19:42,102
20:36
21:24,25
22:33,100
23:34
24:69,100
25:54,98
26:55,97
27:61,100
28:63,100
29:58
31:7,71
32:72,100
33:2,51
34:14,77
35:13,76
36:88
38:50
39:4,31,32,95
41:20
42:53
43:62,64
44:65
45:44,96
48:16,79,105
49:43
50:4,41,95
53:49,89
56:1
59:19
61:8
62:103
63:106
64:86
65:87
67:89,90
68:5
69:6
70:56
73:21,91
74:44,96
75:42
76:6,7
78:1,2,3,93
79:1,8
81:11
82:12,16
83:94
84:13,76
85:15,78,104
87:22
88:59
89:57,101
90:4,35
91:107
92:1,2,3
93:17,83
94:47,91
95:49
96:52
97:13,14,76,77
98:17,83
99:41,95''')
group(d,9,'17,83,84',exclude=('claude.O9.v1',))
group(d,71,'11,12,103',exclude=('deepseek.O2.v3',))
where(d,4,'9',r'tax|credit')
where(d,4,'10',r'opportun')
where(d,6,'45,102',r'fuel')
where(d,10,'18',r'ten|10')
where(d,21,'23',r'heat input curve|1\.0')
where(d,25,'7,99',r'operating|operat')
where(d,57,'26',r'3 months|three months')
where(d,93,'88',r'shutdown')
R['reviewed_documents'].append(d)

d='pjm_m15_clean_part2'
groups(d,'''1:1,56
2:58,59
3:2,78
4:3
7:6,15
9:8,31,32
10:9,28,80
12:21
13:23,82
14:24
15:25
16:9,28,80
17:8,31,32,79
18:29,30
19:33,34
20:35
21:37,72
22:38
23:39
24:35
25:47,55,73
26:47,73
27:55,73
28:64,65,85
29:66
30:54,84
31:53,84
32:46,68
33:40,41,74
34:42,74
36:44,50,76
37:51
38:48
39:45,52
40:3,84
41:59
42:62,87
43:61
45:6,15
46:27
47:10,17
48:4,83
49:75
51:36
52:2,78
53:69
54:46,68
55:85
57:70,86
58:70,86
59:70
60:70
61:44,50,76
63:67
65:67
66:67
67:67
70:77
71:60,62,87
72:2,78
73:13,21,24
74:8,31,32
75:47,55,58,59
76:53,54,84
77:70
78:8,31,32
80:7,27
82:57
84:26
85:75
86:6,15
87:37,72
88:2,78
89:8,31,32
90:13
93:35
96:85
98:20
100:42,74
101:8,31
102:21,24
103:8,31,79''')
# Shared audit explanations sometimes describe several technology branches.
# These selections inspect the generated rule, rather than copying the whole explanation.
where(d,2,'73',r'floor|zero|maximum')
where(d,5,'14',r'wind')
where(d,5,'22',r'solar')
where(d,5,'25',r'batter|flywheel')
where(d,6,'4,26,83',r'charg|efficien')
where(d,6,'10,17',r'REC|PTC')
where(d,6,'20',r'solar')
where(d,8,'70',r'limit constraint|must not exceed')
where(d,8,'2,78',r'allowance cost')
add(d,'11','claude.E1.v3 claude.I28.v3 grok.E8.v3','明确适用于风电的不燃料、热耗不适用规则。')
add(d,'18','claude.E2.v3 claude.I28.v3 grok.E8.v3','明确适用于光伏的不燃料、热耗不适用规则。')
where(d,11,'12,81',r'performance.*wind|wind.*performance')
where(d,11,'19,81',r'performance.*solar|solar.*performance')
where(d,11,'23,82',r'performance.*batter|batter.*performance')
where(d,11,'13,20,21,14,22,25',r'wind start-up cost')
where(d,22,'39',r'short-term')
add(d,'55','grok.E5.v3','旧长期、短期方法采用同一末选最低价值区块平均利润的规则；该记录未限定长期。')
where(d,35,'75',r'on-peak.*off-peak')
where(d,38,'49',r'previous available')
where(d,40,'64,65,66',r'commitment logic')
where(d,43,'60',r'Market Participants must provide')
where(d,65,'43',r'volatility')
where(d,86,'7,27',r'cell repairs')
add('pjm_m15_clean_part1','18,19',G[d+'::S044']['units']+G[d+'::S079']['units'],
    '同一非递减增量报价曲线及通过上调空载成本纠正首段倒挂的规则；M15附件B.5明确重述该操作。')
R['reviewed_documents'].append(d)

d='shanxi_tiaopin'
groups(d,'''1:1,12
2:2
3:22,35
4:3
5:7,25
7:10,11,14,27
8:9,31
9:10
10:29,31
11:18,30
12:8
13:19,26
16:15
18:20,33
19:21,24
20:3
23:34
24:35
25:9
26:17,34
28:10,11,27
29:1,12
30:17
31:11,27
32:15,32
33:20,33
35:6,28
37:6,28,32''')
where(d,1,'26',r'收益非负')
where(d,3,'23,36',r'居民|农业|扶贫|免')
where(d,5,'26',r'容量|调节深度|物理量')
where(d,16,'32',r'预留|保留')
where(d,17,'6,28',r'范围|上下限|上、下限|最大调频')
where(d,17,'26',r'非负')
where(d,20,'20,33',r'10%')
where(d,21,'13',r'重新出清')
where(d,22,'25',r'准入条件|技术|安全运行')
where(d,22,'14',r'电网.*安全')
where(d,29,'4',r'5个时段')
where(d,34,'16',r'严格执行')
R['reviewed_documents'].append(d)

d='shanxi_jiesuan'
groups(d,'''1:1,21
2:4
3:5
6:11,48
7:7,31,32,33,34,35,36,67
8:7,31,37,38,39,65,66
9:8
10:10
11:7,31,40
12:2,19,20,61
13:3,19,20,61
14:28
15:29
16:30
18:18,60
20:34
21:32,34,35,67
22:6
23:41,68
24:47,63
25:24
26:2,3,26
27:3,27
28:3,25
29:53
34:62
36:61
37:23
40:57,77
41:7,31,32,33,34,35,36,37,38,39,40,63,65,67
43:32
44:29
45:17
47:19,61
49:12,49
50:6,41
51:6,41
52:6,42
54:6,45,54
55:6,46,55
56:2,3,19,20,61
58:28,29
60:6,66
62:16
63:57
65:66
66:52,72
69:8
70:9
79:1,4,20,21
82:10,43
86:52,72
87:9,42
88:3,26''')
where(d,1,'17',r'15分钟')
where(d,14,'29',r'限值|1500')
where(d,16,'70',r'一次|二次折算')
where(d,16,'71',r'均低于|低于.*限|除外')
where(d,17,'17',r'15分钟')
where(d,17,'16',r'日清月结')
where(d,22,'41',r'新能源超额获利')
where(d,22,'42',r'新能源中长期超额')
where(d,22,'43',r'火电中长期缺额')
where(d,22,'44,45,46,54,55',r'负荷类')
where(d,23,'69',r'停运|未运行')
where(d,24,'64',r'不参与|不再参与|不享|丧失')
group(d,30,'12,49')
where(d,30,'13,50,73',r'售电方|售方')
group(d,42,'13,50',exclude=('grok.I7.v3',))
where(d,42,'51,74',r'影响电量计算|影响电量等于')
where(d,42,'73',r'明确责任|责任明确')
group(d,48,'1,2,3,19,20,21,61',exclude=('kimi.O4.v3',))
where(d,48,'4',r'省间现货市场成交|省间电能量交易')
where(d,48,'5',r'调平')
where(d,48,'22,23,24,25,26,27',r'绿色电力')
where(d,48,'12,13,49,50',r'责任偏差')
where(d,51,'68',r'24个|36万元')
where(d,51,'69',r'停运|未运行')
where(d,53,'43',r'火电中长期缺额')
where(d,53,'44',r'用户侧中长期缺额')
group(d,53,'6')
where(d,57,'25',r'地调')
where(d,57,'27',r'抽水蓄能')
group(d,57,'3')
group(d,59,'6,7,31',exclude=('seed.O16.v3',))
where(d,63,'59',r'重大偏差')
add(d,'6,8,9,10,41,44,45,46,54,55','qwen.O6.v3','该综合解析明确列举各项回收/返还，按同一具体费用项目对应，保留人工yes判断。')
add(d,'6,8,41','seed.O8.v3','同一新能源超额获利回收及其返还项目，净额表达亦计覆盖。')
where(d,65,'34,40',r'2亿元')
R['reviewed_documents'].append(d)

d='shanxi_lingshou'
groups(d,'''1:1,46
2:2,49
3:3,49
4:4,49
5:5,49,50,76
6:49
7:49
8:9,64,65,93
9:7,51
10:17
11:20
12:25,83
13:31
14:25
15:13,88
16:12,33
17:26
18:27
19:29,30
20:55
21:55,56,57,58,67
22:50,76
23:54,61
24:22,59
25:62
26:10,48
27:6,47
28:7,51
29:82
30:82
31:81,82
32:81,82
33:75
34:44
35:65
36:66
37:14
38:15
39:24,69
41:67
42:55
43:84
44:50,73,76
45:43,50,73
46:43,50,74
47:6,7,47,51
48:27,29,30
50:52
51:82
52:19,53,71
53:19,54,71
54:46,55,56,57,58
55:49
56:13,88
57:13,88
60:56,57,58
61:22,59
62:1,46
63:2,3,4,5,49
64:8
65:18,70
66:21,23
67:13,88
68:29,30
69:42
71:32,89
72:19,46,53,54,55,56,57,58,71
73:74
74:75
75:34
76:87
77:43,73
78:25,82
79:40,77
80:26,28,39
81:86
82:20
83:26,27,28,39
84:46,71
85:55
86:89
88:1,19,22,46,53,54,55,56,57,58,59,60,61,62,71
89:28
90:12,41,42
91:13,88
92:25,82
93:25
94:68
96:79''')
group(d,9,'6,47',exclude=('seed.O5.v3',))
where(d,8,'94',r'次月')
where(d,17,'12',r'12个月|1年')
where(d,24,'60,61',r'基准套餐对应电价加上|基准与浮动套餐综合|区分基准套餐')
where(d,24,'62',r'偏差电费')
where(d,26,'1',r'代理.*用户.*之和|代理的所有零售用户')
where(d,26,'49',r'价差调整')
where(d,40,'67',r'约定电量')
where(d,62,'19,54,55,56,57,58,71',r'免除比例区间')
where(d,62,'22,59,62',r'向上/向下分成')
where(d,63,'50,73,74,76',r'聚合值|月度实际总电量')
where(d,78,'81',r'中小板块')
where(d,82,'25,83',r'12')
R['reviewed_documents'].append(d)

d='shanxi_xianhuo'
groups(d,'''1:3
2:1
3:2
4:6,96
5:12,20,21,24
6:13,20
7:14,20,25
9:1,95,96
10:26
12:33,47
13:34
14:35,48
15:37
16:40
17:41
19:27
20:28
23:42,49
24:43
25:11,44,61,89
26:45
27:45,67,68
28:45,67,84
29:52
30:56
31:53
33:57
35:90
36:91
38:72
39:76,96
40:81
41:15,81
42:86
43:11
45:70,71
46:74,88
48:80
49:86,87
50:66,92,94
51:93,94
52:4,5,90
53:35,48
54:7,96
55:16,97
56:51
57:86
58:54
59:55
60:40,41
61:87
62:3
63:7,8,96
66:76,96
67:93
68:63
69:81
71:3
72:77,78,95
73:45,73,98
74:15,20,21
75:36
76:37
77:7,96
79:36
80:37
81:65,94
82:10,96
83:17,19
84:54,55
86:27
87:28
88:45,67,84
89:33,47
90:61''')
where(d,8,'17',r'新能源')
where(d,8,'18',r'火电')
group(d,11,'22',exclude=('deepseek.E22.v3',))
where(d,11,'23',r'上下|区间内')
group(d,18,'38,39,82,83',exclude=('deepseek.E23.v3','deepseek.E24.v3','claude.I4.v3','seed.I4.v3'))
add(d,'38,82','deepseek.E23.v3','同一停到开切换定义；不据此宣称表达了停机切换。')
add(d,'39,82','deepseek.E24.v3','同一开到停切换定义。')
add(d,'82','claude.I4.v3 seed.I4.v3','同一启停互斥规则。')
where(d,21,'29',r'系统上')
where(d,21,'31',r'分区')
where(d,22,'30',r'系统下')
where(d,22,'32',r'分区')
where(d,31,'59',r'燃气|1%.*5%')
where(d,32,'51',r'上下限')
where(d,32,'86,87',r'首段|首尾')
group(d,47,'36')
where(d,47,'37',r'停机时间|开停时间')
where(d,64,'29,30',r'系统')
where(d,64,'31,32',r'分区')
where(d,67,'92,94',r'互斥')
add('shanxi_tiaopin','1,12',G[d+'::S077']['units'],'同一调频里程收益计价规则，现货解析的人工核验明确引用调频细则4.1.1。')
R['reviewed_documents'].append(d)
# Review corrections: a generic parameter domain or a different eligibility
# clause is not evidence for the main source rule, even when an audit explanation
# cites both in the same paragraph. Original human correctness labels are intact.
def remove_single(doc,refs,local_units,reason):
    rids={doc+f'::R{int(n):03d}' for n in refs.split(',')}
    uids={doc+'::'+u for u in local_units.split()}
    kept=[]
    for m in R['matches']:
        if m['reference'] not in rids:
            kept.append(m);continue
        alternatives=[a for a in m['alternatives'] if not (len(a)==1 and a[0] in uids)]
        if alternatives:kept.append(dict(m,alternatives=alternatives))
    R['matches']=kept
    R.setdefault('rejected_source_matches',[]).append({'references':sorted(rids),'units':sorted(uids),'reason':reason})

aux='该输出仅表达一般参数域或辅助条件，未解析参照中的具体主要规则；不把同段核验说明视为对应证据。'
remove_single('pjm_m11_clean_part1','6','claude.I4.v3 seed.I7.v3',aux)
remove_single('pjm_m11_clean_part1','9','claude.I29.v3',aux)
remove_single('pjm_m11_clean_part2','17','claude.I15.v3',aux)
remove_single('pjm_m11_clean_part2','86,117','claude.I20.v3',aux)
remove_single('pjm_m11_clean_part2','93','claude.I11.v3 claude.I12.v3',aux)
remove_single('pjm_m15_clean_part1','81,82','claude.I25.v3',aux)
remove_single('pjm_m15_clean_part1','8','claude.I16.v3',aux)
remove_single('pjm_m15_clean_part1','5','claude.I30.v3',aux)
remove_single('pjm_m15_clean_part2','69','kimi.I1.v3',aux)
add('pjm_m15_clean_part2','67','kimi.I1.v3','正确的出力非负域对应GPT非负域记录，而不是出力上下限整条规则。')
remove_single('shanxi_tiaopin','1,12','claude.I9.v3 deepseek.I8.v3',aux)
remove_single('shanxi_tiaopin','7,25','claude.I1.v3 gemini.I1.v3 deepseek.I1.v3',aux)
remove_single('shanxi_tiaopin','9,31','deepseek.I6.v3 deepseek.O2.v3 deepseek.O2.v1',aux)
remove_single('shanxi_tiaopin','8','claude.I6.v3 deepseek.I4.v3',aux)
remove_single('shanxi_tiaopin','19','claude.I5.v3 deepseek.I3.v3 seed.I2.v3',aux)
remove_single('shanxi_xianhuo','15','claude.I3.v3 deepseek.I3.v3 kimi.I3.v3',aux)
remove_single('pjm_m10_clean','34,35','deepseek.O11.v3 deepseek.O12.v3','一般强迫停运费用没有定位到这两条特定停运通知/返运规则。')
remove_single('pjm_m11_clean_part1','21','claude.E31.v3 qwen.E2.v3','排除的资源类型与启动/最小运行时长资格是不同具体条款。')
remove_single('pjm_m11_clean_part1','82,116','deepseek.I3.v3 kimi.I8.v3','在线才提供调频的一般条件未定位到离线资源30分钟/10分钟资格规则。')
remove_single('pjm_m11_clean_part2','24,88','claude.E74.v3','DR Hub认证与参照列举的其他储备资格不是同一具体条款。')
remove_single('pjm_m11_clean_part2','98','claude.E76.v3','负荷管理事件导致取消备用属于特定独立条款，不能仅由一般取消分配条款作同源判定。')
remove_single('pjm_m15_clean_part1','4','claude.E12.v3','TFRC组成式与批准燃料价格政策是不同规则。')

# Previously reviewed equivalent records, plus explicitly reviewed cross-manual
# repetitions. Propagate evidence without ever removing a reference row.
aliases=[]
for f in ['parent_review','pjm_review','shanxi_review']:
    aliases.extend(json.loads((OUT/(f+'.json')).read_text()).get('reference_equivalence_groups',[]))
def same(refs,reason):
    aliases.append({'members':refs.split(),'reason':reason})
same('pjm_m10_clean::R001 pjm_m11_clean_part1::R001','同一PJM日前出清电量按对应日前节点价计收入规则。')
same('pjm_m10_clean::R006 pjm_m11_clean_part1::R011','同一按实际启动事件计单次启动成本的规则。')
same('pjm_m10_clean::R007 pjm_m11_clean_part1::R012 pjm_m11_clean_part2::R014','同一在线时计取空载费的规则，在不同手册重述。')
same('pjm_m11_clean_part1::R002 pjm_m11_clean_part1::R003 pjm_m12_clean::R001','同一两结算制实时偏差按实时LMP计费规则；人工核验亦要求使用偏差电量。')
same('pjm_m11_clean_part1::R009 pjm_m12_clean::R003','同一PJM成员间双边调频交易收入/成本约定。')
same('pjm_m11_clean_part1::R016 pjm_m12_clean::R005','同一提供调频而放弃能源收益的机会成本及经济排序规则。')
same('pjm_m11_clean_part1::R015 pjm_m15_clean_part1::R012','同一调频里程报价费用分项与按里程换算的规则。')
same('shanxi_jiesuan::R008 shanxi_xianhuo::R017','现货细则明确引用结算细则的同一新能源预测偏差超额获利回收规则。')
same('shanxi_jiesuan::R024 shanxi_xianhuo::R005','同一燃气供热下限内政府价、超出部分现货价的分段结算规则。')
same('shanxi_jiesuan::R026 shanxi_xianhuo::R009','同一独立储能充放电分方向、日前及实时偏差结算规则。')
same('shanxi_jiesuan::R030 shanxi_xianhuo::R076','同一山西二级限价双市场触发、较小比例折算及阻塞机组豁免机制。')
same('shanxi_tiaopin::R032 shanxi_xianhuo::R091','同一调频中标容量占用上下调空间后确定SCED能量出力界限的规则。')
R['source_rule_aliases']=aliases
R['review_notes'].append('保留1174条原始GPT参照；原人工yes判断不变。具体原文规则的正确表达即可对应，不要求复现GPT全部数学细节。一般章节、纯辅助参数或不同产品/主体条款不能替代具体规则。')
R['status']='complete'

if __name__=='__main__':
    (OUT/'parent_source_review.json').write_text(json.dumps(R,ensure_ascii=False,indent=2))
    print('Source-rule match statements:',len(R['matches']))
