# gtk pimp-module

[PimpMyRice](https://github.com/daddodev/pimpmyrice) module for GTK 2, 3 and 4 and libadwaita apps. The GTK theme is based on [jasperro/FlatColor](https://github.com/jasperro/FlatColor).

## Set up

```bash
pimp module install gtk
```

Installing the module links `~/.themes/FlatColor` to the theme in the module folder. It runs on Linux only.

On every theme apply the module:

- writes the theme colors and font into `gtk-2.0/gtkrc`, `gtk-3.0/gtk.css`, `gtk-3.20/gtk.css` and `gtk-4.0/gtk.css` under `~/.themes/FlatColor`
- writes libadwaita colors to `$XDG_CONFIG_HOME/gtk-4.0/pimp.css`, which defaults to `~/.config/gtk-4.0/pimp.css`
- links a new `~/.themes/FlatColor-pimp-<id>` to `FlatColor`, sets it as the GTK theme with `gsettings`, and removes the older links
- sets `org.gnome.desktop.interface color-scheme` to `prefer-dark` when the mode name contains `dark`, and to `prefer-light` otherwise

GTK 3 apps keep a theme's CSS for as long as they run, so setting the same theme name again would not recolor them. The new name makes running apps load the new colors. The module sets the theme only through `gsettings`, so on X11 without a settings daemon, running GTK 3 apps keep their colors until they restart.

libadwaita apps ignore the GTK theme. To color them, add this line to `~/.config/gtk-4.0/gtk.css`, creating the file if needed:

```css
@import url("pimp.css");
```

libadwaita apps read `gtk.css` when they start, so restart them after an apply.

If your session exports `GTK_THEME`, remove it. It pins apps to one theme name, so they ignore the theme the module sets.

## Options

The module reads these keys from the theme and its styles:

- `normal`: libadwaita windows, GTK 3 views and entries
- `panel`: GTK 3 window background and tooltips, libadwaita header bars, sidebars and views
- `dialog`: libadwaita dialogs and popovers
- `accent`: selections and the libadwaita accent
- `primary`: GTK 3 buttons
- `destructive`: error colors
- `muted`, `border.inactive` and `term.color0` to `term.color15`: smaller GTK 3 details
- `font.normal`: `family`, `size` and `weight` for GTK 3, `family`, `style` and `size` for GTK 2

Colors may be translucent. GTK 2 drops the alpha. For example, a style with:

```yaml
panel:
    bg: '#00000080'
```

gives GTK 3 windows and libadwaita header bars a half-transparent black background.
