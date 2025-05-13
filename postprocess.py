#!/usr/bin/python3

import sys
import os
import csv
import string

template = '''
<html>
<head>
  <title>Will it scale?</title>
  <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
  <script src="plot.js"></script>
</head>

<body>
  <div id="plot"></div>
  <script>
    var data = $data;
    createPlot(data, '$title');
  </script>
</body>
</html>
'''

report_temp = '''
<html>
<head>
  <title>Will it scale report</title>
</head>
<body>
  <table>
    <thead>
      <tr>
        <th>name</th>
        <th>description</th>
      </tr>
    </thead>
    <tbody>
{linkers}
    </tbody>
  </table>
</body>
</html>
'''
case_data = []

def parse_data(csvfile):
    data = []
    fp = open(csvfile)
    csv_reader = csv.reader(fp, dialect='excel')
    for row in csv_reader:
        data.append(row)
    fp.close()
    return data


def process(base):
    csvfile = base + '.csv'
    titlefile = base + '.title'
    htmlfile = base + '.html'

    data = parse_data(csvfile)
    title = open(titlefile).readline().strip()

    t = string.Template(template)
    html = t.substitute(data=data, title=title)

    open(htmlfile, 'w').write(html)
    print('Created %s' % (htmlfile))

    case_data.append((base, title, htmlfile))

def for_each_file(dirname, subdirs, filenames):
    for f in filenames:
        if f.endswith('.csv'):
            process(f)

def generate_report_index(case_data, outfile='report.html'):
    case_data.sort(key=lambda x: x[0])
    hyperlinks = "".join([
        f"      <tr>\n"
        f"        <td>{name}</td>\n"
        f"        <td><a href=\"{htmlfile}\">{title}</a></td>\n"
        f"      </tr>\n"
        for name, title, htmlfile in case_data
    ])
    html = report_temp.format(linkers=hyperlinks)
    with open(outfile, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Created {outfile}")

if __name__ == '__main__':

    for root, dirs, files in os.walk('.'):
        if root == '.':
            for f in files:
                if f.endswith('.csv'):
                    tmp = f.split('.', 1)
                    try:
                        process(tmp[0])
                    except:
                        sys.exit(1)

    # Generate the report html
    generate_report_index(case_data)
