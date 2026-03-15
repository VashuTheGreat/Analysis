import json, pathlib
paths=["Titanic-Data-Analysis/Titanic.ipynb", "Iris-Flower-Classifier/Iris.ipynb"]
for path in paths:
    data=json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    print(path)
    for cell in data['cells'][:5]:
        print('cell type', cell['cell_type'])
        if cell['cell_type']=='markdown':
            text=''.join(cell['source']).strip().replace('\n',' ')
            print(' markdown:', text[:200])
        else:
            src=''.join(cell['source']).strip().replace('\n',' ')
            print(' code:', src[:200])
    print('---')
