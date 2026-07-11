%global tl_name uvaletter
%global tl_revision 78821

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.3
Release:	%{tl_revision}.1
Summary:	Unofficial letterhead template for the University of Amsterdam
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/uvaletter
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/uvaletter.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/uvaletter.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is an unofficial LaTeX package that provides a letterhead template
for the University of Amsterdam. The design mimics the official Word
template of the University and complies with the University's house
style.

