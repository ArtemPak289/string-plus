const $ = (s) => document.querySelector(s),
  form = $("form"),
  result = $("output");
let seq = 0;
async function run(e) {
  e?.preventDefault();
  const id = ++seq;
  $("#alert").textContent = "";
  try {
    const r = await fetch("/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(inputs()),
      signal: AbortSignal.timeout(5000),
    });
    const data = await r.json();
    if (id !== seq) return;
    if (data.error) throw Error(data.error);
    show(data);
  } catch (error) {
    if (id === seq) {
      result.textContent = "—";
      $("#alert").textContent = error.message;
    }
  }
}
form.onsubmit = run;
const op = $("#op"),
  text = $("#text");
function inputs() {
  return { text: text.value, op: op.value, extra: $("#extra").value };
}
function show(data) {
  result.textContent = data.text;
  $("#meta").textContent = data.bytes + " bytes · s21_" + op.value + "()";
  $("#hex").textContent = data.hex || "Empty string";
  $("#copy").disabled = false;
}
form.oninput = () => {
  seq++;
  $("#copy").textContent = "Copy text";
  $("#copy").disabled = true;
  result.textContent = "—";
  $("#hex").textContent = $("#meta").textContent = "";
};
op.onchange = () => {
  $("#extra").hidden = op.value !== "insert";
  run();
};
$("#clear").onclick = () => {
  text.value = "";
  text.focus();
  run();
};
$("#copy").onclick = async () => {
  try {
    await navigator.clipboard.writeText(result.textContent);
    $("#copy").textContent = "Copied";
  } catch {
    $("#alert").textContent = "Select the output to copy it manually.";
  }
};
run();
