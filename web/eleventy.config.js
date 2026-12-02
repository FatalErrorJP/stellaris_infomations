export default function (eleventyConfig) {
  // 静的ファイルをそのまま出力先へコピー
  eleventyConfig.addPassthroughCopy({ "public": "." });

  // 中間生成HTMLは単独のページとしてdistに出力しない
  eleventyConfig.ignores.add("src/generated/**");

  return {
    dir: {
      input: "src",
      includes: "_includes",
      output: "../docs",
    },
    htmlTemplateEngine: "njk",
    markdownTemplateEngine: "njk",
  };
}