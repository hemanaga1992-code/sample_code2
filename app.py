from flask import Flask, request, render_template_string
import time

app = Flask(__name__)

HTML = """

<!DOCTYPE html>

<html>

<head>

<title>Pattern Search Using Files</title>

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial;
}

body{

background:
linear-gradient(
135deg,
#4facfe,
#00f2fe
);

height:100vh;

display:flex;

justify-content:center;

align-items:center;

}

.card{

width:600px;

background:white;

padding:40px;

border-radius:20px;

box-shadow:
0 10px 30px rgba(0,0,0,.2);

text-align:center;

}

h1{

margin-bottom:25px;

}

input{

margin:15px;

}

button{

width:100%;

padding:14px;

background:#007BFF;

color:white;

border:none;

border-radius:10px;

font-size:18px;

cursor:pointer;

}

.result{

margin-top:20px;

padding:20px;

background:#eef5ff;

border-radius:10px;

}

</style>

</head>

<body>

<div class="card">

<h1>Pattern Search From Files</h1>

<form method="POST" enctype="multipart/form-data">

<label>
Upload Text File
</label>

<br>

<input
type="file"
name="textfile"
required>

<br>

<label>
Upload Pattern File
</label>

<br>

<input
type="file"
name="patternfile"
required>

<br><br>

<button>
Search
</button>

</form>

{% if result is not none %}

<div class="result">

<p>
Pattern Position:
<b>{{ result }}</b>
</p>

<p>
Text Length:
<b>{{ txt_len }}</b>
</p>

<p>
Pattern Length:
<b>{{ pat_len }}</b>
</p>

<p>
Execution Time:
<b>{{ exetime }}</b>
seconds
</p>

</div>

{% endif %}

</div>

</body>

</html>

"""


def function1(txt, pat, m, n):

    for i in range(m - n + 1):

        if txt[i:n+i] == pat:
            return i

    return -1


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    txt_len = None
    pat_len = None
    exetime = None

    if request.method == "POST":

        text_file = request.files["textfile"]
        pattern_file = request.files["patternfile"]

        txt = text_file.read().decode("utf-8").strip()
        pat = pattern_file.read().decode("utf-8").strip()

        stime = time.time()

        time.sleep(1)

        result = function1(
            txt,
            pat,
            len(txt),
            len(pat)
        )

        etime = time.time()

        txt_len = len(txt)
        pat_len = len(pat)

        exetime = round(
            etime - stime + 1,
            6
        )

    return render_template_string(
        HTML,
        result=result,
        txt_len=txt_len,
        pat_len=pat_len,
        exetime=exetime
    )


if __name__ == "__main__":

    app.run(debug=True)