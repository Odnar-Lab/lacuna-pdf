# Fremde Bestandteile / Third-party code

Der Ordner `app/vendor` ist der unveränderte Build von EmbedPDF 3.11.0 (ohne Source-Maps und Typdateien).
`app/vendor` is the unmodified EmbedPDF 3.11.0 build (without source maps and type files).

- **EmbedPDF**, Apache License 2.0, https://github.com/embedpdf/embed-pdf-viewer (`licenses/EmbedPDF-Apache-2.0.txt`)
- **PDFium** (as WebAssembly), BSD 3-Clause and Apache 2.0, https://pdfium.googlesource.com/pdfium/ , including the libraries it is built with
  - Portions of this software are copyright © The FreeType Project (https://freetype.org). All rights reserved.
  - This software is based in part on the work of the Independent JPEG Group.
  - libjpeg-turbo, OpenJPEG, Little CMS, libpng, zlib, Anti-Grain Geometry
- **Libraries compiled into the JavaScript files** (among them Preact and PKI.js by Peculiar Ventures) keep their own licences.
- **Fonts for typed signatures**, SIL Open Font License 1.1: Allura, Caveat, Great Vibes (`licenses/*-OFL.txt`)
- **Noto fonts** (Hebrew, Arabic), © Google, Apache License 2.0 (`licenses/Noto-Apache-2.0.txt`)

## Python (nur im Windows-Paket / Windows package only)

Der Ordner `python` ist das unveränderte „Windows embeddable package“ 3.14.11 von https://www.python.org/, PSF License (`python/LICENSE.txt`).
The `python` folder is the unmodified Windows embeddable package 3.14.11 from python.org, PSF License.

## PDFium, BSD 3-Clause

Copyright 2014 The PDFium Authors

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

- Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
- Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
- Neither the name of Google Inc. nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
