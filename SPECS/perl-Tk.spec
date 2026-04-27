# RU: В perl-пакетах тесты не запускаем, но оставляем опциональный bcond для совместимости.
# EN: Do not run tests for Perl packages, but keep an optional bcond for compatibility.
%bcond_without perl_Tk_enables_optional_test

Name:           perl-Tk
Version:        804.036
Release:        1%{?dist}
Summary:        Perl Graphical User Interface ToolKit
Summary(ru):    Графический интерфейс Tk для Perl
License:        (GPL-1.0-or-later OR Artistic-1.0-Perl) AND SWL
URL:            https://metacpan.org/release/Tk
Source0:        https://cpan.metacpan.org/authors/id/S/SR/SREZIC/Tk-%{version}.tar.gz

Patch0:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-widget.patch
# modified version of http://ftp.de.debian.org/debian/pool/main/p/perl-tk/perl-tk_804.027-8.diff.gz
Patch1:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-debian.patch.gz
# fix segfaults as in #235666 because of broken cashing code
Patch2:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-seg.patch
Patch3:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-c99.patch
# Fix STRLEN vs int pointer confusion in Tcl_GetByteArrayFromObj()
# It breaks tests with Perl 5.38 on s390* (BZ#2222638)
Patch4:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-Fix-STRLEN-vs-int-pointer-confusion-in-Tcl_GetByteAr.patch
 
# Fix build with clang 16
# https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=271521
Patch5:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-Fix-build-with-clang-16.patch
# Avoid using incompatible pointer type in pregcomp2.c
Patch6:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-pregcomp2.c-Avoid-using-incompatible-pointer-type.patch
# Avoid using incompatible pointer type for `old_warn`
# https://github.com/eserte/perl-tk/issues/98
Patch7:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-Avoid-using-incompatible-pointer-type-for-old_warn.patch
# Avoid using incompatible pointer type in function 'GetTextIndex'
# https://github.com/eserte/perl-tk/issues/103
Patch8:         https://src.fedoraproject.org/rpms/perl-Tk/raw/rawhide/f/perl-Tk-Fix-incompatible-pointer-type-in-function-GetTextIndex.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker)

BuildRequires:  freetype-devel
BuildRequires:  libX11-devel
BuildRequires:  libXft-devel
BuildRequires:  libjpeg-devel
BuildRequires:  libpng-devel

Requires:       perl(locale)

Provides:       perl(Tk) = %{version}
Provides:       perl(Tk::LabRadio) = 4.004

%{?perl_default_filter}

# RU: Фильтруем «лишние» unversioned Provides.
# EN: Filter “extra” unversioned Provides.
%global         __provides_exclude %{?__provides_exclude:%__provides_exclude|}perl\\(Tk\\)
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Clipboard\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Frame\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Listbox\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Scale\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Scrollbar\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Table\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Toplevel\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Widget\\)$
%global         __provides_exclude %__provides_exclude|perl\\(Tk::Wm\\)$

%description
This is a re-port of a Perl interface to Tk8.4. C code is derived from Tcl/Tk8.4.5. It also includes C code parts of Tix8.1.4. The Perl code corresponding to Tix's Tcl code is not fully implemented. Perl API is essentially the same as the Tk800 series, with documented differences (see pod/804delta.pod).

%description -l ru
Это порт интерфейса Perl к Tk8.4. C-код основан на Tcl/Tk8.4.5 и включает части Tix8.1.4. Perl-часть, соответствующая Tcl-коду Tix, реализована не полностью. API в целом совместим с серией Tk800, но есть отличия (см. pod/804delta.pod).

%package        devel
Summary:        perl-Tk ExtUtils::MakeMaker support module
Summary(ru):    Поддержка ExtUtils::MakeMaker для perl-Tk
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
ExtUtils::MakeMaker helper modules shipped by perl-Tk.

%description -l ru -n %{name}-devel
Вспомогательные модули ExtUtils::MakeMaker, поставляемые с perl-Tk.

%prep
%setup -n Tk-%{version}

# RU: Помогаем генераторам распознать Perl-скрипты.
# EN: Help generators recognize Perl scripts.
find . -type f -exec %{__perl} -MConfig -pi -e 's,^(#!)(/usr/local)?/bin/perl\b,$Config{startperl}, if ($. == 1)' {} \;

# RU: Эти файлы не должны быть исполняемыми.
# EN: These files must not be executable.
chmod -x pod/Popup.pod Tixish/lib/Tk/balArrow.xbm

# RU: Patch0 (widget docs) не применяется в этой сборке; при необходимости применить вручную: %patch -P0 -p1.
# EN: Patch0 (widget docs) is not applied in this build; apply manually if needed: %patch -P0 -p1.
# RU: Patch1 (Debian) не применяется; при необходимости применить вручную: %patch -P1 -p1.
# EN: Patch1 (Debian) is not applied; apply manually if needed: %patch -P1 -p1.

%patch -P2 -p1 -b .seg
%patch -P3 -p1 -b .c99
%patch -P4 -p1
%patch -P5 -p1
%patch -P6 -p1
%patch -P7 -p1
%patch -P8 -p1

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    X11LIB=%{_libdir} \
    XFT=1 \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

find . -name Makefile | xargs %{__perl} -pi -e 's/$/ -std=gnu99/ if /^CCFLAGS/; s/^\tLD_RUN_PATH=[^\s]+\s*/\t/'
%make_build

%install
%make_install

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

# RU: Демо не ставим в vendorarch (не нужно как часть модуля).
# EN: Do not install demos into vendorarch (not needed as part of the module).
mkdir -p __demos
cp -a %{buildroot}%{perl_vendorarch}/Tk/demos __demos || :
find __demos -type f -exec chmod -x {} \; || :
rm -rf %{buildroot}%{perl_vendorarch}/Tk/demos

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%doc Changes README README.linux ToDo pTk/*license* __demos/demos demos/widget COPYING
%doc blib/man1/widget.1
%{_bindir}/p*
%{_bindir}/tkjpeg
%{perl_vendorarch}/auto/Tk
%{perl_vendorarch}/Tie*
%{perl_vendorarch}/Tk*
%exclude %{perl_vendorarch}/Tk/MMutil.pm
%exclude %{perl_vendorarch}/Tk/install.pm
%exclude %{perl_vendorarch}/Tk/MakeDepend.pm
%{_mandir}/man1/ptked*
%{_mandir}/man1/ptksh*
%{_mandir}/man1/tkjpeg*
%{_mandir}/man3/Tie*
%{_mandir}/man3/Tk*
%exclude %{_mandir}/man1/widget.1*
%exclude %{_bindir}/gedi
%exclude %{_bindir}/widget

%files devel
%dir %{perl_vendorarch}/Tk
%{perl_vendorarch}/Tk/MMutil.pm
%{perl_vendorarch}/Tk/install.pm
%{perl_vendorarch}/Tk/MakeDepend.pm

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 804.036-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)