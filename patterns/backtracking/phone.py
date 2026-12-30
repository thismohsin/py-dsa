#                          kpc("78", "", [])
#                                 |
#                          ch = '7'
#                          roq = "8"
#                          asf = ""
#                                 |
#                     CODES[7] = "tu" # for loop
#                          /             \
#                         /               \
#                   c = 't'             c = 'u'
#                      |                   |
#               asf + c = "t"       asf + c = "u"
#                      |                   |
#               kpc("8", "t", res)  kpc("8", "u", res)
#                      |                   |
#                   ch = '8'             ch = '8'
#                   roq = ""             roq = ""
#                      |                   |
#               CODES[8] = "vwx"    CODES[8] = "vwx" # for loop
#                 /    |    \         /    |    \
#                /     |     \       /     |     \
#               v      w      x     v      w      x
#               |      |      |     |      |      |
#             "tv"   "tw"   "tx"  "uv"   "uw"   "ux"
#               |      |      |     |      |      |
#         kpc("",tv) kpc("",tw) ... kpc("",ux)
#               |      |      |     |      |      |
#           ques="" ques="" ...  ques="" ques=""
#               |      |      |     |      |      |
#           BASE CASE BASE CASE ... BASE CASE
#               |      |      |     |      |      |
#           append   append  ...  append  append
#               |      |      |     |      |      |
#               tv     tw     tx    uv     uw     ux



CODES = [".;", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tu", "vwx", "yz"]

#kpc("7", "",[])
def kpc(ques, asf, res):
    # 1. BASE CASE: No digits left in ques
    if len(ques) == 0:        # Triggered at kpc("", "t", []) and kpc("", "u", [t])
        res.append(asf)        # Adds "t" to res -> ['t'], then adds "u" -> ['t', 'u']
        return                 # Exits this call and goes back to the 'for' loop below

    # 2. PEEL OFF FIRST DIGIT
    ch = ques[0]               # '7'
    roq = ques[1:]             # "" (empty string, no digits left after '7')

    # 3. LOOP OVER LETTERS FOR '7'
    letters = CODES[int(ch)]   # "tu"
    for c in letters:          # Loop 1: c = 't' | Loop 2: c = 'u'
        kpc(roq, asf + c, res) # Call 1: kpc("", ""+"t", []) -> returns here -> Call 2: kpc("", ""+"u", [t])

# --- RUN ---
result = []                    # Starts empty: []
kpc("7", "", result)           # Fills 'result' in-place during the base cases
print(result)                  # Output: ['t', 'u']


CODES = [".;", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tu", "vwx", "yz"]

# kpc("78", "", [])
def kpc(ques, asf, res):
    # 1. BASE CASE: No digits left in ques
    if len(ques) == 0:        # Triggered 6 times: ("","tv"), ("","tw"), ("","tx"), ("","uv"), ("","uw"), ("","ux")
        res.append(asf)        # Grows res step-by-step: ['tv'] -> ['tv','tw'] -> ... -> ['tv','tw','tx','uv','uw','ux']
        return                 # Exits base case and goes back to the active 'for' loop below

    # 2. PEEL OFF FIRST DIGIT
    ch = ques[0]               # Level 1: '7'  | Level 2: '8'
    roq = ques[1:]             # Level 1: "8"  | Level 2: "" (empty)

    # 3. LOOP OVER LETTERS
    letters = CODES[int(ch)]   # Level 1: "tu" | Level 2: "vwx"
    for c in letters:          # Level 1 loops 't','u' | Level 2 loops 'v','w','x'
        kpc(roq, asf + c, res) # Level 1 calls: kpc("8", "t", []), then later kpc("8", "u", ['tv','tw','tx'])
                               # Level 2 calls: kpc("", "tv", []), kpc("", "tw", ['tv']), kpc("", "tx", ['tv','tw']) ...

# --- RUN ---
result = []                    # Starts empty: []
kpc("78", "", result)          # Fills 'result' in-place across all 6 base cases
print(result)                  # Output: ['tv', 'tw', 'tx', 'uv', 'uw', 'ux']
