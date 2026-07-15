%% cv.cls
%% Minimal, modern one-column CV class
%% Used by: main.tex (do not edit main.tex per-CV, edit data/*.tex instead)

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{cv}[2026/07/15 v1.0 Custom CV class]
\LoadClass[10pt,a4paper]{article}

\RequirePackage[margin=1.8cm,top=1.4cm,bottom=1.4cm]{geometry}
\RequirePackage[T1]{fontenc}
\RequirePackage[utf8]{inputenc}
\RequirePackage{xcolor}
\RequirePackage{helvet}
\renewcommand{\familydefault}{\sfdefault}
\RequirePackage{titlesec}
\RequirePackage{enumitem}
\RequirePackage{graphicx}
\RequirePackage{etoolbox}
\RequirePackage{ragged2e}
\RequirePackage[english,french,ngerman]{babel}
\RequirePackage[hidelinks,colorlinks=true]{hyperref}

%% ---------- Language switch ----------
% \cvsetlanguage expects \CVLANG to be one of: en, fr, de
\newcommand{\cvsetlanguage}{%
  \ifdefined\CVLANG
    \ifstrequal{\CVLANG}{fr}{\selectlanguage{french}}{%
    \ifstrequal{\CVLANG}{de}{\selectlanguage{ngerman}}{%
    \selectlanguage{english}}}%
  \else
    \selectlanguage{english}
  \fi
}

%% ---------- Colors ----------
\definecolor{cvblue}{HTML}{1B5E8C}
\definecolor{cvgray}{HTML}{444444}
\definecolor{cvline}{HTML}{CFCFCF}

\hypersetup{urlcolor=cvblue, linkcolor=cvblue}

\pagestyle{empty}
\setlength{\parindent}{0pt}

%% ---------- Photo toggle (set from the command line via \CVPHOTO) ----------
\newtoggle{cvphoto}
\ifdefined\CVPHOTO
  \ifnum\CVPHOTO=1
    \toggletrue{cvphoto}
  \else
    \togglefalse{cvphoto}
  \fi
\else
  \togglefalse{cvphoto}
\fi

%% ---------- Section styling ----------
\titleformat{\section}
  {\Large\bfseries\color{cvblue}}
  {}{0em}{}
  [{\color{cvline}\titlerule[0.9pt]}]
\titlespacing{\section}{0pt}{14pt}{7pt}

\newcommand{\cvsubheading}[1]{{\bfseries #1}}

%% ---------- List style for bullets ----------
\setlist[itemize]{leftmargin=1.15em, itemsep=1pt, topsep=2pt, parsep=0pt, label=\textbullet}

%% ---------- Header ----------
% \cvheader{Name}{Job Title}{Contact line 1}{Contact line 2}{Photo file}
\newcommand{\cvheader}[5]{%
  \iftoggle{cvphoto}{%
    \noindent
    \begin{minipage}[t]{0.72\textwidth}
      \vspace{0pt}
      {\Huge\bfseries #1}\par
      \vspace{4pt}
      {\Large\color{cvblue} #2}\par
      \vspace{6pt}
      {\small\color{cvgray} #3\par #4}
    \end{minipage}%
    \hfill
    \begin{minipage}[t]{0.24\textwidth}
      \vspace{0pt}
      \raggedleft
      \IfFileExists{#5}{%
        \includegraphics[width=3.1cm,height=3.6cm,keepaspectratio]{#5}%
      }{}%
    \end{minipage}\par
  }{%
    \noindent
    {\Huge\bfseries #1}\par
    \vspace{4pt}
    {\Large\color{cvblue} #2}\par
    \vspace{6pt}
    {\small\color{cvgray} #3\par #4}
  }%
  \vspace{4pt}
}

%% ---------- Body blocks ----------
% \cvsummary{text}
\newcommand{\cvsummary}[1]{\small #1\par}

% \cventry{Title}{Date}{bullet items as itemize block}
\newcommand{\cventry}[3]{%
  \cvsubheading{#1}\hfill{\itshape\footnotesize #2}\par
  \vspace{2pt}
  {\small
  \begin{itemize}
    #3
  \end{itemize}}
  \vspace{2pt}
}

% \cventrynobullets{Title}{Date}  -- for one-liner project entries
\newcommand{\cventryhead}[2]{\cvsubheading{#1}\hfill{\itshape\footnotesize #2}\par\vspace{2pt}}

% \cvskillrow{Category}{items}
\newcommand{\cvskillrow}[2]{\small\textbf{#1:} #2\par\vspace{1pt}}

% \cveducation{Degree}{Date}{School}
\newcommand{\cveducation}[3]{%
  \cvsubheading{#1}\hfill{\itshape\footnotesize #2}\par
  \small #3\par
  \vspace{3pt}
}

% \cvlanguage{Language}{Level}
\newcommand{\cvlanguage}[2]{\small\textbf{#1:} #2\par\vspace{1pt}}
