import re
from sage.misc.latex import latex
from sage.misc.latex import LatexExpr
from sage.calculus.var import var
from sage.calculus.var import function
from sage.calculus.functional import derivative,diff
from sage.repl.rich_output.pretty_print import show

# Define regular expression pattern
RE_DERIV = re.compile(r'(\\mathrm{D}_({\d+ *(, *\d+)*}))\\left\((?P<function>u|f|g)\\right\)')
RE_PARENTU = re.compile(r'\\left\([ufg]\\right\)')
RE_POLAR_VARS = re.compile(r'\\left\(r *\\cos\\left\(\{*(\\)*[a-zA-Z]+\}*\\right\), r *\\sin\\left\(\{*(\\)*[a-zA-Z]+\}*\\right\)(, t)*\\right\)')
#RE_POLAR_VARS = re.compile(r'\\left\(r *\**\\cos\\left\((\\)*[a-zA-Z]+\\right\), r *\**\\sin\\left\((\\)*[a-zA-Z]+\\right\)(, t\\right\))*')

x,y,z,t = var('x,y,z,t')

def pretty_show(expr, variables=[x,y,t]):
    # Get the LaTeX string
    latex_expr = latex(expr)
    # Convert it to a normal string for ease of processing
    str_expr = str(latex_expr)
    #breakpoint()
    # Define recursive function to handle derivatives
    def replace_derivatives(str_expr):
        replacements = {}
        # Use finditer to match regular expressions and group the results
        for match in RE_DERIV.finditer(str_expr):
            # Extract groups
            full_match, indices, _,_ = match.groups()
            # Get variable indices
            var_nums = list(map(int, re.findall(r'\d+', indices)))
            # Construct the replacement string
            replacement_str = f"{match['function']}"+"_{"
            for num in var_nums:
                replacement_str += f"{latex(variables[num])}"
            replacement_str += "}"
            replacements[full_match] = replacement_str
            
        # Replace the derivatives in the string representation
        for k, v in replacements.items():
            str_expr = str_expr.replace(k, v)
            str_expr = RE_PARENTU.sub("",str_expr)
            str_expr = RE_POLAR_VARS.sub("",str_expr)
            
        # Call the function recursively if there are still derivatives to replace
        if RE_DERIV.search(str_expr):
            return replace_derivatives(str_expr)
        else:
            return str_expr

    str_expr = replace_derivatives(str_expr)
    
    # Convert the string representation to a LatexExpr
    latex_expr = LatexExpr(str_expr)
    
    show(latex_expr)
    #return str_expr