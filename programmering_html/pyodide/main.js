// It's inside a string which we make into a blob, because Chrome gives a CORS error if we try to load it directly when testing locally
webWorkerCode = `import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.6/full/pyodide.mjs";

async function loadPyodideAndPackages() {
    self.pyodide = await loadPyodide();
    // Set up stdout redirection
    const decoder = new TextDecoder();
    self.pyodide.setStdout({write(buf) {
            self.postMessage({ stdout: decoder.decode(buf) });
            return buf.length;
        }
    });
    self.postMessage({ ready: true });
}

let pyodideReadyPromise = loadPyodideAndPackages();

self.onmessage = async function(event) {
    await pyodideReadyPromise;

    if (event.data.type === "unpackZip") {
        await self.pyodide.unpackArchive(event.data.buffer, "zip", {extractDir: event.data.extractDir});
        self.postMessage({zipReady: true, id: event.data.id});
        return;
    }

    // Normal Python execution
    var { id, python } = event.data;
    try {
        await self.pyodide.loadPackagesFromImports(python);
        const dict = pyodide.globals.get('dict');
        const globals = dict();
        const locals = dict();
        let results = await self.pyodide.runPythonAsync(python, {globals: globals, locals: locals});
        globals.destroy();
        locals.destroy();
        dict.destroy();
        self.postMessage({ done: true, id: id });
    } catch (error) {
        self.postMessage({ error: error.message, id: id });
    }
};`
const t0 = performance.now();
const blobURL = URL.createObjectURL(new Blob([webWorkerCode], { type: 'application/javascript' }));
var pyodideWorker = new Worker(blobURL, { type: "module" });
window.pyodideWorker = pyodideWorker;
var outputElement = document.getElementById('output');
var outputPlaceholder = document.getElementById('output-placeholder');
var noOutputMessage = document.getElementById('no-output-message');
var runButton = document.getElementById('run-button');
runButton.disabled = true;
//var stopButton = document.getElementById('stop-button');

function onmessage(event) {
    var data = event.data;
    if (data.ready) {
        const t1 = performance.now();
        console.log(`Pyodide loaded in ${t1 - t0} milliseconds.`);
        runButton.disabled = false;
        runButton.innerHTML = `<i class="fas fa-play"></i> ${runButton.dataset.readyLabel}`;
        // Tell other scripts that the worker is ready.
        window.dispatchEvent(new CustomEvent("pyodide-ready"));
        return;
    }
    if (data.stdout) {
        outputPlaceholder.hidden = true;
        noOutputMessage.hidden = true;
        outputElement.textContent += data.stdout;
    }
    if (data.error) {
        outputPlaceholder.hidden = true;
        noOutputMessage.hidden = true;
        let new_lines = [];
        let keep_lines = true;
        for (const line of data.error.split('\n')) {
            if (line.includes('.zip/_pyodide/_base.py"')) {
                keep_lines = false;
            } else if (line.startsWith('  File "<exec>"')) {
                keep_lines = true;
            }
            if (keep_lines) {new_lines.push(line);}
        }
        data.error = new_lines.join('\n');
        outputElement.innerHTML += "<span class='code-error'></span>";
        outputElement.lastChild.textContent += data.error;
    }
    if (data.done || data.error) {
        runButton.disabled = false;
        if (outputElement.textContent.length == 0) {
            noOutputMessage.hidden = false;
        }   
    }
};
pyodideWorker.onmessage = onmessage;

function run_code() {
    var script = document.getElementById('code-input').value;
    console.log(script);
    if (script.length == 0) {alert(runButton.dataset.emptyCodeMessage); return;}
    outputElement.textContent = '';
    outputPlaceholder.hidden = true;
    noOutputMessage.hidden = true;
    runButton.disabled = true;
    pyodideWorker.postMessage({ id: 0, python: script });
}

// Stop code is not used currently. Could also be done without needing to reload Pyodide
function stop_code() {
    pyodideWorker.interrupt();
    outputElement.textContent += "\nExecution stopped.";
    runButton.disabled = true;
    stopButton.disabled = true;

    pyodideWorker = new Worker(blobURL, { type: "module" });
    window.pyodideWorker = pyodideWorker;
    pyodideWorker.onmessage = onmessage;
}

// Event listeners
runButton.addEventListener('click', run_code);
//stopButton.addEventListener('click', stop_code);