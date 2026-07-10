%global tl_name egpeirce
%global tl_revision 66924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.0
Release:	%{tl_revision}.1
Summary:	Draw existential graphs invented by Charles S. Peirce
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pstricks/contrib/egpeirce
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/egpeirce.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/egpeirce.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package is for drawing existential graphs invented and developed by
philosopher and polymath Charles S. Peirce. It also contains new and
unique symbols for several types of linear logical operators Peirce
invented and used in his larger logical system.

