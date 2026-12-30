# Stellar Steel · Interactive steelworks

![Stellar Steel](showcase/cover.svg)

[简体中文](README.md) · [Architecture & roadmap · 中文](DEVELOPMENT.md) · [Checks](https://github.com/wenjun-uni/stellar-steel/actions/workflows/checks.yml) · **[Try it online](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/stellar-steel/)** · [Releases](https://github.com/wenjun-uni/stellar-steel/releases)

Explore an ironmaking and steelmaking plant in a procedural 3D scene. Select equipment from the process list, move the camera to a station and read the related explanation.

![Stellar Steel · Sample session](showcase/preview.png)

## Run the scene

Use Python 3 and a modern browser with WebGL. Run this in the repository root.

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

Open the [local plant view](http://127.0.0.1:8080/). Choose an item from the full equipment list. Drag to orbit, scroll to zoom and reopen the on-screen guide whenever needed. Stop with Ctrl+C.

## Edit and troubleshoot

The layout, geometry, styles and interaction code live in `index.html`. Search for an equipment label to find the associated scene code. No npm dependencies are needed. The first load uses jsDelivr for Three.js and its add-ons. Check network access and hardware acceleration if the canvas remains blank.

All readings and states illustrate a fictional process. The viewer has no link to plant controllers. Do not use it to operate equipment or make production decisions.

## Related projects

[Nexus Energy](https://github.com/wenjun-uni/nexus-energy) · [Battery Line Twin](https://github.com/wenjun-uni/battery-line-twin) · [All projects](https://github.com/wenjun-uni/wenjun-uni)

## License

[MIT](LICENSE) applies to the original code contributed here. Upstream code, third-party data, assets and trademarks retain their own terms.
