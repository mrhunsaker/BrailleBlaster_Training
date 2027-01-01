for i in *.md; do
    pandoc "$i" --pdf-engine=lualatex -o "${i%.*}.pdf"
done
