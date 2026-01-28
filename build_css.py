import os
import subprocess
import glob

def compile_css():
    html_files = glob.glob("*.html")

    for html_file in html_files:
        base_name = os.path.splitext(html_file)[0]
        css_file = f"css/{base_name}.css"

        if not os.path.exists(css_file):
            print(f"Skipping {html_file} (no css file)")
            continue

        print(f"Compiling for {html_file}...")

        # Read original CSS
        with open(css_file, 'r') as f:
            original_css = f.read()

        # Create temp input with directives
        # We need @tailwind utilities so @apply works.
        # We might need @config to point to local config, but CLI picks it up.
        temp_input = f"temp_{base_name}.css"
        with open(temp_input, 'w') as f:
            f.write("@tailwind utilities;\n")
            f.write(original_css)

        output_css = f"css/{base_name}.compiled.css"

        # Run Tailwind CLI
        # We limit content to THIS html file to avoid including unused utilities from others
        cmd = [
            "npx", "tailwindcss",
            "-i", temp_input,
            "-o", output_css,
            "--content", html_file,
            "--minify"
        ]

        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"Generated {output_css}")

            # Now we update the HTML to point to the compiled CSS
            # Actually, I'll just rename the compiled CSS to the original name?
            # Or keep it as .css but with the compiled content.
            # The user asked for `landing_page_1.css`.
            # So I will overwrite the original CSS file with the compiled one.

            os.replace(output_css, css_file)

        except subprocess.CalledProcessError as e:
            print(f"Error compiling {html_file}:")
            print(e.stderr.decode())

        finally:
            if os.path.exists(temp_input):
                os.remove(temp_input)

if __name__ == "__main__":
    compile_css()
