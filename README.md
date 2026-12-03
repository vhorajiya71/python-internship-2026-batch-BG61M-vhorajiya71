import pypandoc

readme = r"""# Website Image Downloader

A simple browser extension that finds images on the current webpage, lets users choose which ones to save, and downloads the selected images through the browser.

## Student Details

- **Student:** Jiya Samirbhai Vhora
- **SPU ID:** 2024008412
- **Project Type:** Browser Extension

## Project Overview

The Website Image Downloader helps users view images available on an active webpage and download only the images they select. It displays image previews, image URLs, and alt text when available. It also reports preview or download failures clearly.

## Main Features

- Detect regular HTML image elements (`<img>`).
- Resolve relative image URLs using the webpage's full URL.
- Display image thumbnails, addresses, and available alt text.
- Select one image, multiple images, or all supported images.
- Download selected images using the browser's download API.
- Show a result for each download, including failures.
- Display a helpful message when no supported images are found.

## Supported Image Types

- **Included in the basic project scope:** regular images loaded through HTML `<img>` elements, including images whose address is available through common image attributes such as `src` or `srcset`.
- **CSS background images:** not included in the basic scope. They can be added as an optional enhancement.

Some images may not be previewable or downloadable because of authentication, temporary URLs, lazy loading, cross-origin restrictions, or website access rules.

## How to Use

1. Open a webpage containing images.
2. Open the Website Image Downloader extension.
3. Let the extension scan the active webpage.
4. Review the thumbnails, image addresses, and alt text.
5. Select one or more images, or use the select-all option.
6. Start the download.
7. Check the status shown for each selected image.

## How Downloads Work

The extension uses the browser's download API. The browser applies its own download settings, such as the chosen download folder and whether to ask where each file should be saved. The extension should report success only after the browser confirms that a download has completed. If a download fails, the extension displays an error for that item while allowing other downloads to continue.

## Technologies

| Technology | Purpose |
|---|---|
| HTML | Extension interface and image list |
| CSS | Layout, thumbnails, selection controls, and status styling |
| JavaScript | Finding images, resolving URLs, selection, and download handling |
| Browser Extension APIs | Accessing the active webpage and managing downloads |

**Python, `requests`, and `beautifulsoup4` are not required** for the normal browser-extension workflow. They would only be relevant if a separate local Python service were deliberately added.

## Permissions and Privacy

The extension needs appropriate browser-extension permissions to inspect the active webpage and start downloads. Exact permissions depend on the browser and the extension manifest. Request only the permissions needed for the features being used, and explain them to users.

## Image Ownership and Responsible Use

Downloading an image does not give the downloader ownership or permission to reuse it. Users should respect copyright, licenses, website terms, and applicable laws. Only download or reuse images when they have permission or a valid legal basis.

## Basic Project Flow

```mermaid
flowchart TD
    A[Open a webpage] --> B[Open the extension]
    B --> C[Find supported images]
    C --> D[Resolve image addresses]
    D --> E[Show previews and details]
    E --> F[User selects images]
    F --> G[Start browser downloads]
    G --> H[Show completed and failed items]
```

## Testing and Completion Checklist

- [ ] Image URLs are resolved correctly, including relative URLs.
- [ ] Thumbnails, image addresses, and available alt text are displayed.
- [ ] The user can select individual images.
- [ ] The user can select multiple images or all supported images.
- [ ] Only selected images are sent to the browser download API.
- [ ] Each failed preview or download is reported clearly.
- [ ] A download is marked complete only after browser confirmation.
- [ ] Other downloads can continue if one item fails.
- [ ] An empty page displays a “No images found” message.

## Project Goal

To provide a simple and user-friendly way to find, preview, select, and download images from a webpage without downloading every image automatically.
"""

output_path = "/mnt/data/README.md"
pypandoc.convert_text(readme, "md", format="md", outputfile=output_path, extra_args=["--standalone"])
print(output_path)
