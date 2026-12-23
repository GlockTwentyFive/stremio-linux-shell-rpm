Name:           stremio-linux-shell
Version:        1.3.1
Release:        2%{?dist}
Summary:        Native GTK4 client for Stremio on Linux

License:        GPL-3.0-only
URL:            https://github.com/Stremio/stremio-linux-shell

Source0:        https://github.com/Stremio/stremio-linux-shell/archive/refs/tags/v%{version}.tar.gz
Source1:        stremio.desktop
Source2:        stremio.sh
Source3:        com.stremio.Stremio.service

BuildRequires:  rust
BuildRequires:  cargo
BuildRequires:  curl
BuildRequires:  gettext
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel
BuildRequires:  webkitgtk6.0-devel
BuildRequires:  mpv-devel
BuildRequires:  libepoxy-devel
BuildRequires:  desktop-file-utils
BuildRequires:  glib2
BuildRequires:  appstream

Requires:       nodejs

%description
Native GTK4 + libadwaita + WebKitGTK + libmpv shell for Stremio on Linux.

%prep
%autosetup -n stremio-linux-shell-%{version}

%build
cargo build --release

%install
# Stremio binary
install -Dm755 target/release/stremio-linux-shell \
    %{buildroot}%{_libexecdir}/stremio/stremio

# Stremio server
install -Dm644 target/server/server.js \
    %{buildroot}%{_libexecdir}/stremio/server.js

# Desktop entry
install -Dm644 %{SOURCE1} \
    %{buildroot}%{_datadir}/applications/com.stremio.Stremio.desktop

# Launcher wrapper script
install -Dm755 %{SOURCE2} \
    %{buildroot}%{_bindir}/stremio

# Icons
install -Dm644 data/icons/com.stremio.Stremio.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/com.stremio.Stremio.svg

install -Dm644 data/icons/symbolic.png \
    %{buildroot}%{_datadir}/icons/hicolor/symbolic/apps/com.stremio.Stremio-symbolic.png

# GSettings schema
install -Dm644 data/com.stremio.Stremio.gschema.xml \
    %{buildroot}%{_datadir}/glib-2.0/schemas/com.stremio.Stremio.gschema.xml

# D-Bus service
install -Dm644 %{SOURCE3} \
    %{buildroot}%{_datadir}/dbus-1/services/com.stremio.Stremio.service

# AppStream metadata
install -Dm644 data/com.stremio.Stremio.metainfo.xml \
    %{buildroot}%{_metainfodir}/com.stremio.Stremio.metainfo.xml

# Translations
install -Dm644 target/locale/es/LC_MESSAGES/stremio.mo \
    %{buildroot}%{_datadir}/locale/es/LC_MESSAGES/stremio.mo

install -Dm644 target/locale/fr/LC_MESSAGES/stremio.mo \
    %{buildroot}%{_datadir}/locale/fr/LC_MESSAGES/stremio.mo

%check
desktop-file-validate \
    %{buildroot}%{_datadir}/applications/com.stremio.Stremio.desktop

appstreamcli validate \
    %{buildroot}%{_metainfodir}/com.stremio.Stremio.metainfo.xml

%files
%license LICENSE

%{_bindir}/stremio

%dir %{_libexecdir}/stremio
%{_libexecdir}/stremio/stremio
%{_libexecdir}/stremio/server.js

%{_datadir}/applications/com.stremio.Stremio.desktop

%{_datadir}/icons/hicolor/scalable/apps/com.stremio.Stremio.svg
%{_datadir}/icons/hicolor/symbolic/apps/com.stremio.Stremio-symbolic.png

%{_datadir}/glib-2.0/schemas/com.stremio.Stremio.gschema.xml
%{_datadir}/dbus-1/services/com.stremio.Stremio.service
%{_metainfodir}/com.stremio.Stremio.metainfo.xml

%{_datadir}/locale/es/LC_MESSAGES/stremio.mo
%{_datadir}/locale/fr/LC_MESSAGES/stremio.mo

%changelog
* Wed Dec 23 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.3.1-1
- Upstream v1.3.1 release

* Sun Oct 11 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.2.2-1
- Upstream v1.2.2 release

* Thu Aug 06 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.2.0-2
- Changelog is now in descending order

* Thu Aug 06 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.2.0-1
- Upstream v1.2.0 release

* Sun Jul 26 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.1.4-2
- Fixed date format in spec file

* Sat Jul 25 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.1.4-1
- Fix screen blank behavior during playback
- Fix gamepad not recognized
- Fix server process running after main one crashed

* Tue Jul 21 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.1.3-1
- upstream v1.1.3 release

* Thu Jul 09 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.1.2-5
- Switched back to building from latest release

* Wed Jul 08 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.1.2-4.main
- Fixed desktop file name

* Wed Jul 08 2026 GlockTwentyFive <redninjaxbt@gmail.com> - 1.1.2-3.main
- Added necessary files and fixed some stuff
