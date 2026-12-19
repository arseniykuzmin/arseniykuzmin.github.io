---
subtitle: LHDのダイバータ分光器のための、2次元エシェル生画像から較正済みスペクトルまでの処理。
hero_caption: >
  LHDの分光器による実際の画像で、28本の曲がった次数を波長で色分けしています。あわせて、ソフトウェアがこの画像から作る1本のスペクトルを示しています。強度は対数目盛りです。
period: 2017–現在
lab: 核融合科学研究所／京都大学
links:
  - label: GitHub
    url: https://github.com/queezz/echelle_spectra
  - label: ドキュメント
    url: https://queezz.github.io/echelle_spectra
  - label: Zenodo DOI
    url: https://doi.org/10.5281/zenodo.21371984
films:
  boron-reel:
    src: /projects/echelle-spectrometer-gui/boron-powder-reel.mp4
    poster: /projects/echelle-spectrometer-gui/boron-powder-reel.webp
    alt: >
      色の縞が並ぶカメラ画像がスペクトルに展開し、放電の進行とともに、水素の線の横でホウ素の線が伸びていく動画。
    caption: >
      1回の放電をスローで再生しています。強度は対数目盛で、後ろの灰色のスペクトルは粉末が届く直前のものです。
gallery:
  - src: /img/echellegui.png
    caption: >
      1枚表示ビューアー。LHDの生画像と、そこから抽出したスペクトル。
---
エシェル分光器は、広い波長範囲の高分解能スペクトルを、曲がった回折次数が並ぶ2次元画像に詰め込みます。そこから較正済みのスペクトルを取り出すには、次数を見つけ、波長を較正し、ショットごとにすべての次数を一貫したやり方で抽出しなければなりません。このツールチェーンは、大型ヘリカル装置のエシェル分光器のためにそれを行います。NIFSで分光器の生画像を処理する自分用のツールとして始まり、公開パッケージへと発展しました。

<!--more-->

## できること

- <a href='https://wiki.python.org/moin/PyQt' target='_blank' rel='noopener noreferrer'>PyQt</a>で書いた1枚表示ビューアー。高速な描画には<a href='https://www.pyqtgraph.org/' target='_blank' rel='noopener noreferrer'>pyqtgraph</a>を使っています。
- 次数パターンと波長の較正。較正ランプを記録している最中に使うライブ較正ベンチもあります。
- 較正のスナップショットと、どの較正がどのショットに対応するかの台帳。処理したスペクトルはすべて、もとになった較正を記録しています。
- ドライブ1台分の生画像をまとめて較正済みのスペクトルキューブに変換するキャンペーン処理コマンドと、キャンペーンを要約する小さなWebページ。
- 管理者権限なしで、持ち込みのノートPCでも動く、バージョンを固定したポータブルなキット。

出力は、[Fulcher-α発光解析ツール](projects/fulcher-alpha-analizer/)をはじめとする後段の解析に使われます。リリースしたバージョンはDOI付きでZenodoに保管しています。

## 1回の放電で見る、画像からスペクトルまで

下の動画は、プラズマにホウ素粉末が落ちていく1回の放電で、この処理を順に見せるものです。カメラの生画像が曲がった縞に分かれ、それがまっすぐになってつながり、400〜800 nmの1本のスペクトルになります。続いて較正済みのスペクトルが放電の進行に合わせてスローで動き、703 nmのホウ素の線が水素の線の横で伸びていきます。色は波長を表しています。

[[boron-reel]]
