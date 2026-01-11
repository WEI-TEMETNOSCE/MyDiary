% =============================================================================
% 模板名称: phd-diary.cls
% 版本号  : v6.4 (Mixed Title Style)
% 说明    :
%   1. 主标题西文：Latin Modern (经典 LaTeX 风格)
%   2. 主标题中文：SimHei (ctex 默认黑体)
%   3. 正文：Times New Roman
% =============================================================================

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{phd-diary}[2026/01/10 v6.4 Mixed Title Style]

% =============================================================================
% 1. 基础文档类
% =============================================================================
\LoadClass[a4paper,11pt,fontset=windows]{ctexart}

% =============================================================================
% 2. 页面布局
% =============================================================================
\RequirePackage[
  a4paper,
  hmargin=1.5cm,
  vmargin=1in,
  headheight=18pt,
  includehead
]{geometry}

% =============================================================================
% 3. 日期格式
% =============================================================================
\RequirePackage{datetime}
\newdateformat{WeekDate}{%
  \dayofweekname{\THEDAY}{\THEMONTH}{\THEYEAR}, \monthname[\THEMONTH] \THEDAY, \THEYEAR
}

% =============================================================================
% 4. 字体设置
% =============================================================================
\RequirePackage{fontspec}
\RequirePackage{unicode-math}

% 1. 正文英文: Times New Roman
\setmainfont{Times New Roman}

% 2. 定义经典 LaTeX 字体 (用于标题英文)
% 这就是你要的 Latin Modern 风格
\newfontfamily\ClassicLaTeX{Latin Modern Roman}

% 3. 数学字体
\setmathfont{Latin Modern Math}

% =============================================================================
% 5. 常用宏包
% =============================================================================
\RequirePackage{xcolor}
\RequirePackage[version=4]{mhchem}
\RequirePackage{amsmath}
\RequirePackage{graphicx}
\RequirePackage{float}
\RequirePackage{booktabs}
\RequirePackage{siunitx}
\sisetup{inter-unit-product = \cdot, per-mode = symbol}

% =============================================================================
% 6. 颜色定义
% =============================================================================
\definecolor{GrayText}{RGB}{120, 120, 120}

% =============================================================================
% 7. 链接与引用
% =============================================================================
\RequirePackage[normalem]{ulem}
\RequirePackage[thickness=0.2pt,color=red]{xeCJKfntef}
\RequirePackage[colorlinks,linkcolor=blue,citecolor=blue,urlcolor=red]{hyperref}
\RequirePackage[style=gb7714-2015,sorting=nyt,date=year,isbn=false]{biblatex}

% =============================================================================
% 8. 页眉页脚
% =============================================================================
\RequirePackage{fancyhdr}
\RequirePackage{lastpage}
\RequirePackage{caption}
\captionsetup{skip=12pt}

\newcommand{\researcher}[1]{\def\researchername{#1}}
\newcommand{\project}[1]{\def\projectname{#1}}

\researcher{Wei}
\project{Personal Notes}

\pagestyle{fancy}
\fancyhf{}
\lhead{\small\scshape\color{GrayText} \researchername\ $|$\ \projectname}
\rhead{\small\color{GrayText} \WeekDate\today}
\cfoot{\small\color{GrayText} Page \thepage\ of \pageref{LastPage}}
\renewcommand{\headrulewidth}{0.5pt}

% =============================================================================
% 9. 日记主标题命令 (核心修改)
% =============================================================================
\newcommand{\logentry}[1]{%
  \vspace{1.5em}
  {\centering
    % \ClassicLaTeX -> 把英文变成 Latin Modern
    % \bfseries     -> 把英文加粗，同时把中文自动切换为黑体 (SimHei)
    \LARGE\ClassicLaTeX\bfseries\color{black} #1\par
  }
  \vspace{2.2em}
}

% =============================================================================
% 10. 段落与行距
% =============================================================================
\RequirePackage{indentfirst}
\setlength{\parindent}{2em}
\xeCJKsetup{CJKecglue = {\hskip 0.12em plus 0.05em}}
\linespread{1.35}

% =============================================================================
% 11. 小标题格式设置
% =============================================================================
\RequirePackage{titlesec}

% Section 保持一致：英文 Latin Modern，中文黑体，左对齐
\titleformat{\section}
  {\ClassicLaTeX\Large\bfseries}{\thesection}{1em}{}

\titleformat{\subsection}
  {\ClassicLaTeX\large\bfseries}{\thesubsection}{1em}{}

\titleformat{\subsubsection}
  {\ClassicLaTeX\normalsize\bfseries}{\thesubsubsection}{1em}{}

% =============================================================================
% End of class
% =============================================================================
