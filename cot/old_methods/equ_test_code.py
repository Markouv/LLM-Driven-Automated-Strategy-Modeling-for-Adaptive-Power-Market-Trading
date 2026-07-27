import ast
import difflib
from codebleu import calc_codebleu
    
class Normalizer(ast.NodeTransformer):
    """
    AST规范化器：
    - 重命名变量/参数为V000001, V000002等（使用填充以确保词典序正确）。
    - 标准化函数名为FUNC0001等。
    - 统一常量值为'CONST'。
    - 对于可交换操作（如加法和乘法），扁平化并排序操作数以忽略顺序。
    """
    def __init__(self):
        self.var_map = {}  # 变量映射
        self.var_count = 0
        self.func_count = 0
    
    def visit_Name(self, node):
        # 处理变量名（加载/存储上下文）
        if node.id not in self.var_map:
            self.var_count += 1
            self.var_map[node.id] = f'V{self.var_count:06d}'
        node.id = self.var_map[node.id]
        return node
    
    def visit_arg(self, node):
        # 处理函数参数名
        if node.arg not in self.var_map:
            self.var_count += 1
            self.var_map[node.arg] = f'V{self.var_count:06d}'
        node.arg = self.var_map[node.arg]
        self.generic_visit(node)
        return node
    
    def visit_FunctionDef(self, node):
        # 标准化函数名
        self.func_count += 1
        node.name = f'FUNC{self.func_count:04d}'
        self.generic_visit(node)
        return node
    
    def visit_Constant(self, node):
        # 统一常量
        node.value = 'CONST'
        return node
    
    def _flatten_commutative(self, node, op_type):
        if not isinstance(node, ast.BinOp) or not isinstance(node.op, op_type):
            return [node]
        
        left_ops = self._flatten_commutative(node.left, op_type)
        right_ops = self._flatten_commutative(node.right, op_type)
        return left_ops + right_ops
    
    def visit_BinOp(self, node):
        # 先递归访问子节点，进行规范化
        self.generic_visit(node)
        
        # 如果是可交换操作（如加法、乘法），扁平化并排序操作数
        if isinstance(node.op, (ast.Add, ast.Mult)):
            op_type = type(node.op)
            operands = self._flatten_commutative(node, op_type)
            
            # 按ast.dump字符串排序操作数
            def dump_key(n):
                return ast.dump(n, annotate_fields=True, include_attributes=False)
            sorted_operands = sorted(operands, key=dump_key)
            
            # 重建左结合的二叉树
            if not sorted_operands:
                return node
            rebuilt = sorted_operands[0]
            for operand in sorted_operands[1:]:
                rebuilt = ast.BinOp(left=rebuilt, op=node.op, right=operand)
            
            return rebuilt
        
        return node    

def normalize_ast(code):
    """解析并规范化代码的AST，返回dump字符串。"""
    try:
        tree = ast.parse(code)
        normalizer = Normalizer()
        normalized_tree = normalizer.visit(tree)
        return ast.dump(normalized_tree, annotate_fields=True, include_attributes=False)
    except SyntaxError:
        return None  # 无效代码

def code_similarity(code1, code2):
    """
    计算两个代码的结构相似度。
    - 返回相似度比率 (0-1)。
    - 如果 > threshold，则判定为“相同”。
    """
    norm1 = normalize_ast(code1)
    norm2 = normalize_ast(code2)
    if norm1 is None or norm2 is None:
        return 0.0
    matcher = difflib.SequenceMatcher(None, norm1, norm2)
    similarity_ratio = matcher.ratio()

    return similarity_ratio

def split_similarity(code1, code2):
    code11 = code1.split("def ")[1].split("# 定义变量")[0]
    code12 = code1.split("# 定义变量")[1].split("# 定义约束")[0]
    code12_inv = "    " + "    ".join(code12.split("    ")[::-1])
    code13 = code1.split("# 定义约束")[1].split("# 定义目标函数")[0]
    code13_inv = "    " + "    ".join(code13.split("    ")[::-1])
    code14 = code1.split("# 定义目标函数")[1].split(".optimize()")[0]
    code14_inv = "    " + "    ".join(code14.split("    ")[::-1])
    
    code21 = code2.split("def ")[1].split("# 定义变量")[0]
    code22 = code2.split("# 定义变量")[1].split("# 定义约束")[0]
    code22_inv = "    " + "    ".join(code22.split("    ")[::-1])
    code23 = code2.split("# 定义约束")[1].split("# 定义目标函数")[0]
    code23_inv = "    " + "    ".join(code23.split("    ")[::-1])
    code24 = code2.split("# 定义目标函数")[1].split(".optimize()")[0]
    code24_inv = "    " + "    ".join(code24.split("    ")[::-1])
    
    code1_var = "def " + code11 + code12
    code1_var_inv = "def " + code11 + code12_inv
    code1_con = "def " + code11 + code13
    code1_con_inv = "def " + code11 + code13_inv
    code1_obj = "def " + code11 + code14
    code1_obj_inv = "def " + code11 + code14_inv
    
    code2_var = "def " + code21 + code22
    code2_var_inv = "def " + code21 + code22_inv
    code2_con = "def " + code21 + code23
    code2_con_inv = "def " + code21 + code23_inv
    code2_obj = "def " + code21 + code24
    code2_obj_inv = "def " + code21 + code24_inv
    
    bleu11 = calc_codebleu([code1_var], [code2_var], lang="python", weights=(0.1, 0.1, 0.4, 0.4), tokenizer=None)
    bleu12 = calc_codebleu([code2_var], [code1_var], lang="python", weights=(0.1, 0.1, 0.4, 0.4), tokenizer=None)
    bleu21 = calc_codebleu([code1_con], [code2_con], lang="python", weights=(0.1, 0.1, 0.4, 0.4), tokenizer=None)
    bleu22 = calc_codebleu([code2_con], [code1_con], lang="python", weights=(0.1, 0.1, 0.4, 0.4), tokenizer=None)
    bleu31 = calc_codebleu([code1_obj], [code2_obj], lang="python", weights=(0.1, 0.1, 0.4, 0.4), tokenizer=None)
    bleu32 = calc_codebleu([code2_obj], [code1_obj], lang="python", weights=(0.1, 0.1, 0.4, 0.4), tokenizer=None)
    
    # print(max(code_similarity(code1_obj, code2_obj), code_similarity(code1_obj_inv, code2_obj_inv)))

    # return (max(code_similarity(code1_var, code2_var), code_similarity(code1_var_inv, code2_var_inv))
    #             +max(code_similarity(code1_con, code2_con), code_similarity(code1_con_inv, code2_con_inv))
    #                  +max(code_similarity(code1_obj, code2_obj), code_similarity(code1_obj_inv, code2_obj_inv)))/3
    
    return (bleu11["codebleu"]+bleu12["codebleu"]+bleu21["codebleu"]+bleu22["codebleu"]+bleu31["codebleu"]+bleu32["codebleu"])/6
    

# 示例使用
if __name__ == "__main__":
    file_path1 = "./code_result/code3.py"
    file_path2 = "./code_result/code5.py"
    with open(file_path1, 'r', encoding='utf-8') as f1:
        code1 = f1.read()
    with open(file_path2, 'r', encoding='utf-8') as f2:
        code2 = f2.read()
    
    print(split_similarity(code1, code2))
    