import React from "react";
import { Composition } from "remotion";
import { AdaShort, ADA_FRAMES } from "./videos/ada/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="AdaShort" component={AdaShort} durationInFrames={ADA_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
