declare module 'imagetracerjs' {
    export function imagedataToSVG(imagedata: ImageData, options?: any): string;
    export function imageToSVG(url: string, callback: (svgstr: string) => void, options?: any): void;
    // Add other functions if needed
}
