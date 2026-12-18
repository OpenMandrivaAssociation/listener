Summary:	A sounds detection program
Name:	listener
Version:	2.0.1
Release:	1
License:	GPL-2.0-only
Group:	Sound
Url:		https://www.vanheusden.com/listener/
Source0:	https://www.vanheusden.com/listener/%{name}-%{version}.tgz
Patch0:	listener-2.0.1-fix-makefile-paths.patch
Patch1:	listener-2.0.1-fix-format-warning.patch
BuildRequires:	make
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(ncurses)
BuildRequires:	pkgconfig(portaudio-2.0)
BuildRequires:	pkgconfig(sndfile)

%description
This program listens for sound. If it detects any, it starts recording
automatically and also automatically stops when things become silent
again.

%files
%doc manual.html license.txt
%config(noreplace) %{_sysconfdir}/%{name}.conf
%{_bindir}/%{name}
%{_bindir}/setlistener

#-----------------------------------------------------------------------------

%prep
%autosetup -p1


%build
# No configure, only Makefile
%set_build_flags
%make_build


%install
%make_install

