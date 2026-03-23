# Figure Generation Patterns — Academic Deck Engine

Code patterns for the dual-engine figure generation system. Referenced by SKILL.md during figure creation.

## Engine Selection

```
FIGURE DECISION MATRIX
══════════════════════════════════════════════════
Data Type               → Engine          → Output
────────────────────────────────────────────────
Bar/line/scatter charts → Matplotlib      → PNG 300 DPI
Confusion matrices      → Seaborn heatmap → PNG 300 DPI
Comparison tables       → python-pptx     → Native table
Architecture diagrams   → Gemini (→ Mermaid fallback) → PNG
Method flowcharts       → Gemini (→ Mermaid fallback) → PNG
Pipeline diagrams       → Gemini (→ Mermaid fallback) → PNG
Code snippets           → Pygments        → PNG
Timeline/Gantt          → Mermaid         → PNG
══════════════════════════════════════════════════
```

## Engine 1: Matplotlib/Seaborn (Data Charts)

### Academic Style Defaults

Always apply these settings before generating any chart:

```python
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns

# Academic defaults
plt.rcParams.update({
    'figure.figsize': (10, 6),
    'figure.dpi': 300,
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'axes.grid': True,
    'grid.alpha': 0.3,
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# Colorblind-friendly palette
PALETTE = ["#1E3A5F", "#C0392B", "#27AE60", "#F39C12", "#8E44AD"]
sns.set_palette(PALETTE)
```

### Pattern: Bar Chart (Comparison Results)

```python
"""Pattern: comparison bar chart for method vs baselines."""
import matplotlib.pyplot as plt
import numpy as np

methods = ["Baseline", "Method A", "Method B", "Ours"]
scores = [25.6, 27.8, 33.3, 50.0]
colors = ["#4A4A5A", "#4A4A5A", "#4A4A5A", "#1E3A5F"]  # Highlight "Ours"

fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
bars = ax.bar(methods, scores, color=colors, width=0.6, edgecolor='white')
ax.set_ylabel("Task Completion Rate (%)")
ax.set_ylim(0, max(scores) * 1.2)

# Add value labels on bars
for bar, score in zip(bars, scores):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f"{score:.1f}%", ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig("OUTPUT_PATH", dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
```

### Pattern: Line Chart (Scaling / Trend)

```python
"""Pattern: line chart showing performance across conditions."""
import matplotlib.pyplot as plt
import numpy as np

x_values = [10, 30, 50, 100]
method_a = [50.0, 33.3, 28.0, 24.4]
method_b = [50.0, 48.0, 45.5, 43.3]

fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
ax.plot(x_values, method_a, 'o-', color="#C0392B", linewidth=2, markersize=8, label="URL-based")
ax.plot(x_values, method_b, 's-', color="#1E3A5F", linewidth=2, markersize=8, label="Tool-based")

ax.set_xlabel("Number of Pages")
ax.set_ylabel("Task Completion Rate (%)")
ax.legend(frameon=True, fancybox=False, edgecolor='gray')
ax.set_ylim(0, 60)

plt.tight_layout()
plt.savefig("OUTPUT_PATH", dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
```

### Pattern: Heatmap (Confusion Matrix / Ablation)

```python
"""Pattern: heatmap for ablation or confusion matrix."""
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

data = np.array([[50.0, 33.3, 24.4], [50.0, 48.0, 43.3]])
row_labels = ["URL-based", "Tool-based"]
col_labels = ["10 pages", "30 pages", "100 pages"]

fig, ax = plt.subplots(figsize=(8, 4), dpi=300)
sns.heatmap(data, annot=True, fmt=".1f", cmap="YlOrRd",
            xticklabels=col_labels, yticklabels=row_labels,
            cbar_kws={'label': 'Completion Rate (%)'},
            linewidths=0.5, ax=ax)
ax.set_title("")  # Action title goes on the slide, not on the chart

plt.tight_layout()
plt.savefig("OUTPUT_PATH", dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
```

### Import Whitelist

Before executing any generated Matplotlib code, validate imports:

```python
import ast

ALLOWED_IMPORTS = {'matplotlib', 'seaborn', 'numpy', 'pandas', 'math'}

def validate_imports(code: str) -> bool:
    """Return True if code only imports allowed packages."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_module = alias.name.split('.')[0]
                if root_module not in ALLOWED_IMPORTS:
                    return False
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root_module = node.module.split('.')[0]
                if root_module not in ALLOWED_IMPORTS:
                    return False
    return True
```

If validation fails: regenerate the code with explicit instruction: "Use only matplotlib, seaborn, numpy, pandas. Do NOT import os, subprocess, pathlib, shutil, or any other standard library module."

### Parallel Execution

```python
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed

def execute_matplotlib_scripts(scripts: list[tuple[str, str]]) -> dict[str, str]:
    """
    Execute multiple matplotlib scripts in parallel.
    scripts: list of (script_name, python_code) tuples
    Returns: dict of {script_name: output_png_path} for successful scripts
    """
    results = {}

    def run_script(name: str, code: str) -> tuple[str, str | None]:
        with tempfile.NamedTemporaryFile(suffix='.py', mode='w', delete=False) as f:
            f.write(code)
            script_path = f.name
        output_path = f"/tmp/academic_ppt_fig_{name}.png"
        try:
            subprocess.run(
                ['python3', script_path],
                timeout=30,
                capture_output=True,
                text=True,
                check=True,
            )
            return name, output_path
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as e:
            return name, None

    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(run_script, name, code): name
                   for name, code in scripts}
        for future in as_completed(futures):
            name, path = future.result()
            if path:
                results[name] = path

    return results
```

## Engine 2: Gemini Image Generation (Concept Diagrams)

### When to Use

Use Gemini for diagrams that need:
- Rich visual layout (boxes, arrows, layers)
- Labeled components with clear hierarchy
- Academic style (clean, minimal, publication-ready)

Do NOT use Gemini for:
- Data charts (Matplotlib is mathematically precise)
- Code snippets (Pygments is pixel-perfect)
- Tables (python-pptx native tables are better)

### Prompt Template

```
Generate a clean, publication-quality academic diagram with these requirements:

CONTENT: {description of what the diagram shows}
STYLE: White background, clean lines, minimal color (navy #1E3A5F and gray #4A4A5A only),
       sans-serif labels, no decorative elements, no 3D effects, no shadows.
LAYOUT: {horizontal/vertical flow, or hierarchical, or grid}
LABELS: {list of labels that MUST appear, spelled exactly as given}
SIZE: Landscape orientation, suitable for embedding in a presentation slide.

IMPORTANT: Every label must be spelled exactly as specified. Do not paraphrase or abbreviate.
```

### Sequential Execution with Rate Limiting

```python
import time

def generate_gemini_figures(prompts: list[tuple[str, str]],
                           client) -> dict[str, bytes]:
    """
    Generate concept diagrams sequentially with rate limiting.
    prompts: list of (figure_name, prompt_text) tuples
    Returns: dict of {figure_name: png_bytes}
    """
    results = {}
    for name, prompt in prompts:
        for attempt in range(2):  # Max 2 attempts
            image_data = generate_concept_diagram(prompt)
            if image_data:
                results[name] = image_data
                break
            elif attempt == 0:
                time.sleep(30)  # Backoff on first failure
        time.sleep(2)  # Rate limit between calls
    return results
```

### Mermaid Fallback

When Gemini is unavailable, generate Mermaid syntax instead:

```python
def generate_mermaid_diagram(description: str) -> str:
    """
    Generate Mermaid syntax from a description.
    Claude generates this — the function just wraps execution.
    """
    # Example output:
    return """
    graph TD
        A[Input: Paper PDF] --> B[Content Extraction]
        B --> C[Section Parser]
        C --> D[Slide Structuring]
        D --> E[Figure Generation]
        E --> F[PPTX Assembly]
        F --> G[Output: .pptx]
    """

def render_mermaid_to_png(mermaid_code: str, output_path: str) -> bool:
    """Render Mermaid to PNG using mmdc CLI."""
    import subprocess, tempfile
    with tempfile.NamedTemporaryFile(suffix='.mmd', mode='w', delete=False) as f:
        f.write(mermaid_code)
        mmd_path = f.name
    try:
        subprocess.run(
            ['mmdc', '-i', mmd_path, '-o', output_path, '-w', '1200', '-H', '800',
             '--backgroundColor', 'white'],
            timeout=30, check=True, capture_output=True,
        )
        return True
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError, FileNotFoundError):
        return False
```

## Code Snippet Figures (Pygments)

```python
from pygments import highlight
from pygments.lexers import get_lexer_by_name
from pygments.formatters import ImageFormatter

def code_to_png(code: str, output_path: str, language: str = "python"):
    """Render code snippet as a syntax-highlighted PNG image."""
    lexer = get_lexer_by_name(language)
    formatter = ImageFormatter(
        font_name="Menlo",        # Monospace font
        font_size=14,
        line_numbers=False,
        style="friendly",         # Light background, good for slides
        image_pad=20,
        line_pad=4,
    )
    result = highlight(code, lexer, formatter)
    with open(output_path, 'wb') as f:
        f.write(result)
```

## Figure Embedding in python-pptx

```python
from pptx.util import Inches, Emu
from PIL import Image

def embed_figure(slide, image_path: str, area: dict):
    """Embed a figure into a slide, respecting the figure area bounds."""
    img = Image.open(image_path)
    img_w, img_h = img.size
    aspect = img_w / img_h

    max_w = area["max_width"]
    max_h = area["max_height"]

    # Scale to fit within area while maintaining aspect ratio
    if aspect > (max_w / max_h):
        width = max_w
        height = int(width / aspect)
    else:
        height = max_h
        width = int(height * aspect)

    # Center horizontally
    left = area["left"] + (max_w - width) // 2
    top = area["top"]

    slide.shapes.add_picture(image_path, left, top, width, height)
```
